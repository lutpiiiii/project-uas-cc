from models.db import get_connection


def get_dosen_by_user(user_id):
    """
    Mengambil data dosen berdasarkan user_id.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM dosen
        WHERE user_id = %s
    """, (user_id,))

    dosen = cursor.fetchone()

    cursor.close()
    connection.close()

    return dosen


def get_dosen_by_id(dosen_id):
    """
    Mengambil data dosen berdasarkan id.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM dosen
        WHERE id = %s
    """, (dosen_id,))

    dosen = cursor.fetchone()

    cursor.close()
    connection.close()

    return dosen


def update_dosen(user_id, nama, email):
    """
    Mengubah data profil dosen.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE dosen
        SET
            nama=%s,
            email=%s
        WHERE user_id=%s
    """, (
        nama,
        email,
        user_id
    ))

    connection.commit()

    cursor.close()
    connection.close()

    return True


def get_total_tugas(dosen_id):
    """
    Menghitung total tugas yang diterima dosen.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM tugas
        WHERE dosen_id=%s
    """, (dosen_id,))

    total = cursor.fetchone()

    cursor.close()
    connection.close()

    return total["total"]


def get_total_sudah_dinilai(dosen_id):
    """
    Menghitung jumlah tugas yang sudah dinilai.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM tugas
        WHERE dosen_id=%s
        AND status='Sudah Dinilai'
    """, (dosen_id,))

    total = cursor.fetchone()

    cursor.close()
    connection.close()

    return total["total"]


def get_total_belum_dinilai(dosen_id):
    """
    Menghitung jumlah tugas yang belum dinilai.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM tugas
        WHERE dosen_id=%s
        AND status='Belum Dinilai'
    """, (dosen_id,))

    total = cursor.fetchone()

    cursor.close()
    connection.close()

    return total["total"]