from werkzeug.security import check_password_hash
from models.db import get_connection


def login_user(nomor_induk, password):
    """
    Mengecek login user berdasarkan nomor induk dan password.
    Mengembalikan data user jika login berhasil.
    """

    connection = get_connection()
    cursor = connection.cursor()

    # Ambil data user
    cursor.execute("""
        SELECT *
        FROM users
        WHERE nomor_induk = %s
    """, (nomor_induk,))

    user = cursor.fetchone()

    if not user:
        cursor.close()
        connection.close()
        return None

    # Cek password
    if not check_password_hash(user["password"], password):
        cursor.close()
        connection.close()
        return None

    # Ambil data lengkap sesuai role
    if user["role"] == "mahasiswa":

        cursor.execute("""
            SELECT
                u.id,
                u.nomor_induk,
                u.role,
                m.nama,
                m.email
            FROM users u
            JOIN mahasiswa m
                ON u.id = m.user_id
            WHERE u.id = %s
        """, (user["id"],))

    else:

        cursor.execute("""
            SELECT
                u.id,
                u.nomor_induk,
                u.role,
                d.nama,
                d.email
            FROM users u
            JOIN dosen d
                ON u.id = d.user_id
            WHERE u.id = %s
        """, (user["id"],))

    user_data = cursor.fetchone()

    cursor.close()
    connection.close()

    return user_data