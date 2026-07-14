from models.db import get_connection


def insert_nilai(tugas_id, dosen_id, nilai, komentar):
    """
    Menambahkan nilai tugas.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO nilai
        (
            tugas_id,
            dosen_id,
            nilai,
            komentar
        )
        VALUES
        (%s,%s,%s,%s)
    """, (
        tugas_id,
        dosen_id,
        nilai,
        komentar
    ))

    connection.commit()

    cursor.close()
    connection.close()

    return True


def update_nilai(id_nilai, nilai, komentar):

    connection = get_connection()
    cursor = connection.cursor()

    sql = """
        UPDATE nilai
        SET
            nilai = %s,
            komentar = %s
        WHERE id = %s
    """

    cursor.execute(
        sql,
        (
            nilai,
            komentar,
            id_nilai
        )
    )

    connection.commit()

    cursor.close()
    connection.close()

    return True


def delete_nilai(nilai_id):
    """
    Menghapus data nilai.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM nilai
        WHERE id=%s
    """, (nilai_id,))

    connection.commit()

    cursor.close()
    connection.close()

    return True


def get_nilai_by_id(nilai_id):
    """
    Mengambil satu data nilai.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM nilai
        WHERE id=%s
    """, (nilai_id,))

    data = cursor.fetchone()

    cursor.close()
    connection.close()

    return data


def get_nilai_by_tugas(id_tugas):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *

        FROM nilai

        WHERE tugas_id = %s
        """,
        (id_tugas,)
    )

    data = cursor.fetchone()

    cursor.close()
    connection.close()

    return data


def get_nilai_mahasiswa(mahasiswa_id):
    """
    Mengambil seluruh nilai milik mahasiswa.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT

            mk.nama_mk,

            t.judul_tugas,

            n.nilai,

            n.komentar,

            n.tanggal_nilai

        FROM nilai n

        JOIN tugas t
            ON n.tugas_id = t.id

        JOIN mata_kuliah mk
            ON t.mata_kuliah_id = mk.id

        WHERE t.mahasiswa_id = %s

        ORDER BY n.tanggal_nilai DESC
    """, (mahasiswa_id,))

    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return data