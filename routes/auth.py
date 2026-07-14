from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from models.user_model import login_user

auth_bp = Blueprint("auth", __name__)


# ==========================
# HALAMAN LOGIN
# ==========================
@auth_bp.route("/")
def login():
    # Jika sudah login, arahkan ke dashboard sesuai role
    if "user_id" in session:

        if session["role"] == "mahasiswa":
            return redirect(url_for("mahasiswa.dashboard"))

        elif session["role"] == "dosen":
            return redirect(url_for("dosen.dashboard"))

    return render_template("auth/login.html")


# ==========================
# PROSES LOGIN
# ==========================
@auth_bp.route("/login", methods=["POST"])
def proses_login():

    nomor_induk = request.form["nomor_induk"].strip()
    password = request.form["password"]

    if not nomor_induk or not password:
        flash("Nomor induk dan password harus diisi.", "warning")
        return redirect(url_for("auth.login"))

    user = login_user(nomor_induk, password)

    if user:
        # Simpan data pengguna ke session
        session.permanent = True
        
        session["user_id"] = user["id"]
        session["nomor_induk"] = user["nomor_induk"]
        session["nama"] = user["nama"]
        session["email"] = user["email"]
        session["role"] = user["role"]

        if user["role"] == "mahasiswa":
            return redirect(url_for("mahasiswa.dashboard"))

        elif user["role"] == "dosen":
            return redirect(url_for("dosen.dashboard"))

    flash("Nomor induk atau password salah!", "danger")
    return redirect(url_for("auth.login"))


# ==========================
# LOGOUT
# ==========================
@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Anda berhasil logout.", "success")

    return redirect(url_for("auth.login"))