#UTS_KRIPTOGRAFI_UMMUL KHAIRIAH
import sqlite3
import hashlib
DATABASE = "users.db"

def inisialisasi_database():
    koneksi = sqlite3.connect(DATABASE)
    kursor = koneksi.cursor()

    kursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            username   TEXT UNIQUE NOT NULL,
            md5_hash   TEXT NOT NULL,
            sha256_hash TEXT NOT NULL
        )
    """)

    koneksi.commit()
    koneksi.close()

def hash_md5(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()

def hash_sha256(password: str) -> str:
    """Menghash password menggunakan algoritma SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()

def registrasi():
    print("\n===== REGISTRASI PENGGUNA =====")
    username = input("Masukkan username : ").strip()
    password = input("Masukkan password : ").strip()

    if not username or not password:
        print("Username dan password tidak boleh kosong!")
        return

    # Hitung hash password
    md5    = hash_md5(password)
    sha256 = hash_sha256(password)

    # Tampilkan informasi hashing
    print(f"\nPassword asli  : {password}")
    print(f"MD5 hash       : {md5}")
    print(f"SHA-256 hash   : {sha256}")

    # Simpan ke database
    koneksi = sqlite3.connect(DATABASE)
    kursor  = koneksi.cursor()

    try:
        kursor.execute(
            "INSERT INTO users (username, md5_hash, sha256_hash) VALUES (?, ?, ?)",
            (username, md5, sha256)
        )
        koneksi.commit()
        print(f"\nAkun '{username}' berhasil dibuat!")
    except sqlite3.IntegrityError:
        # Username sudah ada di database (UNIQUE constraint)
        print(f"\nUsername '{username}' sudah dipakai, coba nama lain.")
    finally:
        koneksi.close()

def login():
    print("\n===== LOGIN PENGGUNA =====")
    username = input("Masukkan username : ").strip()
    password = input("Masukkan password : ").strip()

    if not username or not password:
        print("Username dan password tidak boleh kosong!")
        return

    # Hitung hash dari password yang dimasukkan
    md5_input    = hash_md5(password)
    sha256_input = hash_sha256(password)

    # Tampilkan informasi hashing
    print(f"\nPassword asli  : {password}")
    print(f"MD5 hash       : {md5_input}")
    print(f"SHA-256 hash   : {sha256_input}")

    # Cari pengguna di database berdasarkan username
    koneksi = sqlite3.connect(DATABASE)
    kursor  = koneksi.cursor()

    kursor.execute(
        "SELECT md5_hash, sha256_hash FROM users WHERE username = ?",
        (username,)
    )
    hasil = kursor.fetchone()
    koneksi.close()

    if hasil is None:
        # Username tidak ditemukan
        print(f"\nUsername '{username}' tidak ditemukan.")
        return

    md5_db, sha256_db = hasil

    # Bandingkan hash MD5 dan SHA-256
    if md5_input == md5_db and sha256_input == sha256_db:
        print(f"\nLogin berhasil! Selamat datang, {username}.")
    else:
        print("\nPassword salah, coba lagi.")

def menu_utama():
    inisialisasi_database()

    while True:
        print("       SISTEM LOGIN - KRIPTOGRAFI")
        print("============================================")
        print("  1. Registrasi Pengguna Baru")
        print("  2. Login")
        print("  3. Keluar")
        print("============================================")

        pilihan = input("Pilih menu : ").strip()

        if pilihan == "1":
            registrasi()
        elif pilihan == "2":
            login()
        elif pilihan == "3":
            print("\n Terima kasih telah menggunakan sistem kami ")
            break
        else:
            print("\n Pilihan tidak valid. Silakan pilih 1, 2, atau 3.\n")

if __name__ == "__main__":
    menu_utama()
