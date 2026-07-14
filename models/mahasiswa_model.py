from models.db import get_connection


def get_mahasiswa_by_user(user_id):
    """
    Mengambil data mahasiswa berdasarkan user_id.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM mahasiswa
        WHERE user_id = %s
    """, (user_id,))

    mahasiswa = cursor.fetchone()

    cursor.close()
    connection.close()

    return mahasiswa


def get_mahasiswa_by_id(mahasiswa_id):
    """
    Mengambil data mahasiswa berdasarkan id.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM mahasiswa
        WHERE id = %s
    """, (mahasiswa_id,))

    mahasiswa = cursor.fetchone()

    cursor.close()
    connection.close()

    return mahasiswa


def update_mahasiswa(user_id, nama, prodi, kelas, email):
    """
    Mengubah data profil mahasiswa.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE mahasiswa
        SET
            nama=%s,
            prodi=%s,
            kelas=%s,
            email=%s
        WHERE user_id=%s
    """, (
        nama,
        prodi,
        kelas,
        email,
        user_id
    ))

    connection.commit()

    cursor.close()
    connection.close()

    return True


def get_total_upload(mahasiswa_id):
    """
    Menghitung total tugas yang pernah diupload mahasiswa.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM tugas
        WHERE mahasiswa_id=%s
    """, (mahasiswa_id,))

    total = cursor.fetchone()

    cursor.close()
    connection.close()

    return total["total"]


def get_total_sudah_dinilai(mahasiswa_id):
    """
    Menghitung jumlah tugas yang sudah dinilai.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM tugas
        WHERE mahasiswa_id=%s
        AND status='Sudah Dinilai'
    """, (mahasiswa_id,))

    total = cursor.fetchone()

    cursor.close()
    connection.close()

    return total["total"]


def get_total_belum_dinilai(mahasiswa_id):
    """
    Menghitung jumlah tugas yang belum dinilai.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM tugas
        WHERE mahasiswa_id=%s
        AND status='Belum Dinilai'
    """, (mahasiswa_id,))

    total = cursor.fetchone()

    cursor.close()
    connection.close()

    return total["total"]