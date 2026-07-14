from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    send_file
)

from io import BytesIO

from utils.decorators import login_required, role_required

from models.dosen_model import (
    get_dosen_by_user,
    update_dosen,
    get_total_tugas,
    get_total_sudah_dinilai,
    get_total_belum_dinilai
)

from models.tugas_model import (
    get_tugas_dosen,
    get_tugas_by_id,
    update_status
)

from models.nilai_model import (
    insert_nilai,
    update_nilai,
    get_nilai_by_tugas
)

from services.s3_service import S3Service

s3 = S3Service()

dosen_bp = Blueprint(
    "dosen",
    __name__,
    url_prefix="/dosen"
)


@dosen_bp.route("/dashboard")
@login_required
@role_required("dosen")
def dashboard():

    dosen = get_dosen_by_user(session["user_id"])

    return render_template(
        "dashboard/dosen.html",
        title="Dashboard",
        total_tugas=get_total_tugas(dosen["id"]),
        total_sudah=get_total_sudah_dinilai(dosen["id"]),
        total_belum=get_total_belum_dinilai(dosen["id"])
    )
    
    
@dosen_bp.route("/tugas")
@login_required
@role_required("dosen")
def tugas():

    dosen = get_dosen_by_user(session["user_id"])

    return render_template(
        "tugas/kelola_tugas.html",
        title="Kelola Tugas",
        daftar_tugas=get_tugas_dosen(dosen["id"])
    )


@dosen_bp.route("/download/<int:id_tugas>")
@login_required
@role_required("dosen")
def download(id_tugas):
    tugas = get_tugas_by_id(id_tugas)

    if tugas is None:
        flash("Tugas tidak ditemukan.", "danger")

        return redirect(url_for("dosen.tugas"))
        
    file = s3.download_file(
        tugas["object_key"]
    )
    if file is None:
        flash("File gagal diunduh.", "danger")

        return redirect(url_for("dosen.tugas"))

    return send_file(
        BytesIO(file),
        download_name=tugas["nama_file"],
        as_attachment=True
    )


@dosen_bp.route("/penilaian/<int:id_tugas>", methods=["GET", "POST"])
@login_required
@role_required("dosen")
def penilaian(id_tugas):
    tugas = get_tugas_by_id(id_tugas)
    dosen = get_dosen_by_user(session["user_id"])

    if request.method == "POST":
        nilai = request.form["nilai"]
        komentar = request.form["komentar"]

        # Cek apakah tugas sudah memiliki nilai
        nilai_lama = get_nilai_by_tugas(id_tugas)

        if nilai_lama:

            update_nilai(
                nilai_lama["id"],
                nilai,
                komentar
            )

            flash("Nilai berhasil diperbarui.", "success")

        else:

            insert_nilai(
                tugas["id"],
                dosen["id"],
                nilai,
                komentar
            )

            update_status(tugas["id"])

            flash("Nilai berhasil disimpan.", "success")

        return redirect(url_for("dosen.tugas"))

    return render_template(
        "nilai/penilaian.html",
        title="Penilaian",
        tugas=tugas,
        nilai=get_nilai_by_tugas(id_tugas)
    )


@dosen_bp.route("/profil", methods=["GET", "POST"])
@login_required
@role_required("dosen")
def profil():
    if request.method == "POST":
        update_dosen(
            session["user_id"],
            request.form["nama"],
            request.form["email"]
        )

        flash("Profil berhasil diperbarui.", "success")

        return redirect(url_for("dosen.profil"))

    return render_template(
        "profil/profil.html",
        title="Profil",
        dosen=get_dosen_by_user(session["user_id"])
    )