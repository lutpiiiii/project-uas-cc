from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from werkzeug.utils import secure_filename

from utils.decorators import login_required, role_required

from models.mahasiswa_model import (
    get_mahasiswa_by_user,
    update_mahasiswa,
    get_total_upload,
    get_total_sudah_dinilai,
    get_total_belum_dinilai
)

from models.tugas_model import (
    insert_tugas,
    get_tugas_mahasiswa,
    get_all_mata_kuliah
)

from models.nilai_model import get_nilai_mahasiswa

from services.s3_service import S3Service

s3 = S3Service()


mahasiswa_bp = Blueprint(
    "mahasiswa",
    __name__,
    url_prefix="/mahasiswa"
)


@mahasiswa_bp.route("/dashboard")
@login_required
@role_required("mahasiswa")
def dashboard():

    mahasiswa = get_mahasiswa_by_user(
        session["user_id"]
    )

    return render_template(

        "dashboard/mahasiswa.html",

        title="Dashboard",

        mahasiswa=mahasiswa,

        total_upload=get_total_upload(
            mahasiswa["id"]
        ),

        total_sudah=get_total_sudah_dinilai(
            mahasiswa["id"]
        ),

        total_belum=get_total_belum_dinilai(
            mahasiswa["id"]
        ),

        daftar_tugas=get_tugas_mahasiswa(
            mahasiswa["id"]
        )
    )


@mahasiswa_bp.route( "/upload", methods=["GET","POST"])
@login_required
@role_required("mahasiswa")
def upload():
    mahasiswa = get_mahasiswa_by_user(session["user_id"])
    
    if request.method == "POST":
        mata_kuliah_id = request.form["mata_kuliah_id"]

        judul = request.form["judul_tugas"].strip()

        # Validasi judul tugas
        if len(judul) < 5:
            flash("Judul tugas minimal 5 karakter.", "warning")
            return redirect(request.url)

        if len(judul) > 150:
            flash("Judul tugas maksimal 150 karakter.", "warning")
            return redirect(request.url)

        if "file" not in request.files:
            flash("File tidak ditemukan.", "danger")
            return redirect(request.url)

        file = request.files["file"]

        if file.filename == "":
            flash("Pilih file terlebih dahulu.", "warning")

            return redirect(request.url)

        filename = secure_filename(file.filename).lower()
        
        if not s3.allowed_file(filename):
            flash("Format file tidak didukung.", "danger")

            return redirect(request.url)

        mata_kuliah = next(
            (mk
                for mk in get_all_mata_kuliah()
                if str(mk["id"]) == mata_kuliah_id
            ),
            None
        )

        if mata_kuliah is None:
            flash("Mata kuliah tidak ditemukan.","danger")

            return redirect(request.url)


        object_key = s3.generate_object_key(
            mahasiswa["nim"],
            filename
        )

        success = s3.upload_file(
            file,
            object_key
        )

        try:
            insert_tugas(
                mahasiswa["id"],
                mata_kuliah["dosen_id"],
                mata_kuliah_id,
                judul,
                filename,
                object_key,
                file.content_length or 0,
                file.content_type
            )

        except Exception:
            s3.delete_file(object_key)

            flash("Terjadi kesalahan saat menyimpan data.","danger")

            return redirect(request.url)
        
        flash("Tugas berhasil diupload.", "success")
        return redirect(url_for("mahasiswa.dashboard"))

    mata_kuliah = get_all_mata_kuliah()

    return render_template(
        "tugas/upload.html",
        title="Upload Tugas",
        mata_kuliah=mata_kuliah
    )


@mahasiswa_bp.route("/nilai")
@login_required
@role_required("mahasiswa")
def nilai():

    mahasiswa=get_mahasiswa_by_user(
        session["user_id"]
    )

    return render_template(
        "nilai/lihat_nilai.html",

        title="Lihat Nilai",

        daftar_nilai=get_nilai_mahasiswa(
            mahasiswa["id"]
        )
    )


@mahasiswa_bp.route("/profil", methods=["GET", "POST"])
@login_required
@role_required("mahasiswa")
def profil():
    mahasiswa = get_mahasiswa_by_user(session["user_id"])

    if request.method == "POST":

        update_mahasiswa(
            session["user_id"],
            request.form["nama"],
            request.form["prodi"],
            request.form["kelas"],
            request.form["email"]
        )

        flash("Profil berhasil diperbarui.", "success")

        return redirect(url_for("mahasiswa.profil"))

    return render_template(
        "profil/profil.html",
        title="Profil",
        mahasiswa=mahasiswa
    )