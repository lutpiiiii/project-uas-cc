-- ============================================
-- MEMBUAT DATABASE
-- ============================================

CREATE DATABASE IF NOT EXISTS project_uas_cc;
USE project_uas_cc;

-- ============================================
-- TABEL USERS
-- Digunakan untuk login
-- ============================================

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nomor_induk VARCHAR(30) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    role ENUM('mahasiswa','dosen') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================
-- TABEL MAHASISWA
-- ============================================

CREATE TABLE mahasiswa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    nim VARCHAR(30) NOT NULL UNIQUE,
    nama VARCHAR(100) NOT NULL,
    prodi VARCHAR(100) NOT NULL,
    kelas VARCHAR(20),
    email VARCHAR(100),
    FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);

-- ============================================
-- TABEL DOSEN
-- ============================================

CREATE TABLE dosen (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    nidn VARCHAR(30) NOT NULL UNIQUE,
    nama VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);

-- ============================================
-- TABEL MATA KULIAH
-- ============================================
CREATE TABLE mata_kuliah (
    id INT AUTO_INCREMENT PRIMARY KEY,
    kode_mk VARCHAR(20) NOT NULL UNIQUE,
    nama_mk VARCHAR(100) NOT NULL,
    dosen_id INT NOT NULL,
    FOREIGN KEY (dosen_id)
        REFERENCES dosen(id)
        ON DELETE CASCADE
);

-- ============================================
-- TABEL TUGAS
-- ============================================

CREATE TABLE tugas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    mahasiswa_id INT NOT NULL,
    dosen_id INT NOT NULL,
    mata_kuliah_id INT NOT NULL,
    judul_tugas VARCHAR(150) NOT NULL,
    nama_file VARCHAR(255) NOT NULL,
    object_key VARCHAR(255) NOT NULL,
    ukuran_file BIGINT NOT NULL,
    tipe_file VARCHAR(50),
    tanggal_upload DATETIME DEFAULT CURRENT_TIMESTAMP,

    status ENUM('Belum Dinilai','Sudah Dinilai')
        DEFAULT 'Belum Dinilai',

    INDEX idx_mahasiswa (mahasiswa_id),
    INDEX idx_dosen (dosen_id),
    INDEX idx_status (status),

    FOREIGN KEY (mahasiswa_id)
        REFERENCES mahasiswa(id)
        ON DELETE CASCADE,
    FOREIGN KEY (dosen_id)
        REFERENCES dosen(id)
        ON DELETE CASCADE,
    FOREIGN KEY (mata_kuliah_id)
        REFERENCES mata_kuliah(id)
        ON DELETE CASCADE
);


-- ============================================
-- TABEL NILAI
-- ============================================

CREATE TABLE nilai (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tugas_id INT NOT NULL UNIQUE,
    dosen_id INT NOT NULL,
    nilai DECIMAL(5,2) NOT NULL,
    komentar TEXT,
    tanggal_nilai DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (tugas_id)
        REFERENCES tugas(id)
        ON DELETE CASCADE,
    FOREIGN KEY (dosen_id)
        REFERENCES dosen(id)
        ON DELETE CASCADE
);

-- ============================================
-- DATA USER
-- Password diisi setelah membuat hash
-- ============================================

INSERT INTO users (id, nomor_induk, password, role)
VALUES
(1, '32602400039', 'scrypt:32768:8:1$zXUyqTze4SCNyWaq$133d2bd87a97e11613fe4699dbcfe8039bfbcbc603b9bd5f20e17bcb74bce2f84adcd8bb931505b36ed616cc27795e28788d934cac7d8deffbc9259f57230a99', 'mahasiswa'),
(2, '210600001', 'scrypt:32768:8:1$JHQTmzuFP3aIHtcm$cd2ace939b8b6ab1e43d387a18b58434f82fcaf0a7ba8ea0803135a84cc812bf079a002fbaf700a7c627e9f815f90539da6b5ca4409c25e0bf5497f232ad6b21', 'dosen');

INSERT INTO mahasiswa (user_id, nim, nama, prodi, kelas, email)
VALUES (
    1,
    '32602400039',
    'Lutfi AbdulKarim',
    'Informatika',
    'IF24-A',
    'lutfikarim403@gmail.com'
);

INSERT INTO dosen (user_id, nidn, nama, email)
VALUES (
    2,
    '210600001',
    'Sam Farisa Chaerul Haviana, ST., M.Kom',
    'samfarisa@unissula.ac.id'
);

INSERT INTO mata_kuliah (dosen_id, kode_mk, nama_mk)
VALUES
    (1,'CC001','Cloud Computing'),
    (1,'AI001','Artificial Intelligence');