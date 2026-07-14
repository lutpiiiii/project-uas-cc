from werkzeug.security import generate_password_hash

users = {
    "Mahasiswa": "Mahasiswa123",
    "Dosen": "Dosen123"
}

for nama, password in users.items():
    print(f"{nama} :")
    print(generate_password_hash(password))
    print()