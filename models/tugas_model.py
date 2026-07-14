from models.db import get_connection


def insert_tugas(
    mahasiswa_id,
    dosen_id,
    mata_kuliah_id,
    judul_tugas,
    nama_file,
    object_key,
    ukuran_file,
    tipe_file
):
    """
    Menyimpan metadata tugas ke database.
    """

    connection = get_connection()
    cursor = connection.cursor()

    sql = """
        INSERT INTO tugas
        (
            mahasiswa_id,
            dosen_id,
            mata_kuliah_id,
            judul_tugas,
            nama_file,
            object_key,
            ukuran_file,
            tipe_file
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(sql, (
        mahasiswa_id,
        dosen_id,
        mata_kuliah_id,
        judul_tugas,
        nama_file,
        object_key,
        ukuran_file,
        tipe_file
    ))

    connection.commit()

    cursor.close()
    connection.close()


def get_all_tugas():
    """
    Mengambil seluruh data tugas.
    """

    connection = get_connection()
    cursor = connection.cursor()

    sql = """
        SELECT
            t.id,
            t.judul_tugas,
            mk.nama_mk,
            m.nama AS mahasiswa,
            d.nama AS dosen,
            t.nama_file,
            t.status,
            t.tanggal_upload

        FROM tugas t

        JOIN mahasiswa m
            ON t.mahasiswa_id = m.id

        JOIN dosen d
            ON t.dosen_id = d.id

        JOIN mata_kuliah mk
            ON t.mata_kuliah_id = mk.id

        ORDER BY t.tanggal_upload DESC
    """

    cursor.execute(sql)

    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return data


def get_tugas_mahasiswa(mahasiswa_id):
    """
    Mengambil seluruh tugas milik mahasiswa.
    """

    connection = get_connection()
    cursor = connection.cursor()

    sql = """
        SELECT
            t.*,
            mk.nama_mk
        FROM tugas t

        JOIN mata_kuliah mk
            ON t.mata_kuliah_id = mk.id

        WHERE mahasiswa_id=%s

        ORDER BY tanggal_upload DESC
    """

    cursor.execute(sql, (mahasiswa_id,))

    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return data


def get_tugas_dosen(dosen_id):
    """
    Mengambil seluruh tugas sesuai dosen.
    """

    connection = get_connection()
    cursor = connection.cursor()

    sql = """
        SELECT
            t.id,
            m.nim,
            m.nama AS nama_mahasiswa,
            mk.nama_mk,
            t.judul_tugas,
            t.nama_file,
            t.status,
            t.tanggal_upload
        FROM tugas t
        JOIN mahasiswa m
            ON t.mahasiswa_id = m.id
        JOIN mata_kuliah mk
            ON t.mata_kuliah_id = mk.id
        WHERE t.dosen_id = %s
        ORDER BY t.tanggal_upload DESC
    """

    cursor.execute(sql, (dosen_id,))

    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return data

def get_tugas_by_id(id_tugas):
    """
    Mengambil detail satu tugas.
    """

    connection = get_connection()
    cursor = connection.cursor()

    sql = """
        SELECT
            t.id,
            t.mahasiswa_id,
            t.dosen_id,
            t.mata_kuliah_id,
            t.judul_tugas,
            t.nama_file,
            t.object_key,
            t.status,
            t.tanggal_upload,
            m.nim,
            m.nama AS nama_mahasiswa,
            mk.nama_mk
        FROM tugas t
        JOIN mahasiswa m
            ON t.mahasiswa_id = m.id
        JOIN mata_kuliah mk
            ON t.mata_kuliah_id = mk.id
        WHERE t.id = %s
    """

    cursor.execute(sql, (id_tugas,))

    data = cursor.fetchone()

    cursor.close()
    connection.close()

    return data

def update_status(id_tugas):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""

        UPDATE tugas

        SET status='Sudah Dinilai'

        WHERE id=%s

    """, (id_tugas,))

    connection.commit()

    cursor.close()
    connection.close()
    
    
def delete_tugas(id_tugas):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""

        DELETE FROM tugas

        WHERE id=%s

    """, (id_tugas,))

    connection.commit()

    cursor.close()
    connection.close()
    
    
def get_all_mata_kuliah():
    """
    Mengambil seluruh mata kuliah untuk dropdown upload tugas.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            mk.id,
            mk.kode_mk,
            mk.nama_mk,
            d.id AS dosen_id,
            d.nama AS dosen
        FROM mata_kuliah mk
        JOIN dosen d
            ON mk.dosen_id = d.id
        ORDER BY mk.nama_mk
    """)

    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return data