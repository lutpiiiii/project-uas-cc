from flask import Flask, render_template

from config import Config

from routes.auth import auth_bp
from routes.mahasiswa import mahasiswa_bp
from routes.dosen import dosen_bp

from services.s3_service import S3Service

from utils.helpers import (format_size, format_datetime)


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    # Register Blueprint
    app.register_blueprint(auth_bp)
    app.register_blueprint(mahasiswa_bp)
    app.register_blueprint(dosen_bp)

    # Membuat bucket LocalStack jika belum tersedia
    s3 = S3Service()
    s3.create_bucket()

    # Register filter Jinja
    app.jinja_env.filters["size"] = format_size
    app.jinja_env.filters["tanggal"] = format_datetime

    @app.errorhandler(404)
    def not_found(error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(413)
    def file_too_large(error):
        return render_template("errors/413.html"), 413

    @app.errorhandler(500)
    def internal_error(error):
        return render_template("errors/500.html"), 500

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)