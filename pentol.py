# ==============================
# DAFTAR PENTOL KEKINIAN
# ==============================
username_benar = "Nara"
password_benar = "010110"
data_siswa = [
    {"nama": "Nara", "kelas": "Bos Pentol"},
    {"nama": "Putri", "kelas": "Direktur Pentol"}
]
# ---------- LOGIN ----------
def login():
    print("=== LOGIN SISTEM ===")
    while True:
        user = input("Username: ")
        pw = input("Password: ")
        if user == username_benar and pw == password_benar:
            print("Login berhasil!\n")
            break
        else:
            print("Username atau password salah!\n")
# ---------- CREATE ----------
def tambah_data():
    nama = input("Nama siswa: ")
    kelas = input("Kelas: ")
    siswa = {
        "nama": nama,
        "kelas": kelas
    }
    data_siswa.append(siswa)
    print("Data berhasil ditambahkan!")
# ---------- READ ----------
def lihat_data():
    if len(data_siswa) == 0:
        print("Belum ada data.")
    else:
        print("\n=== DATA SISWA ===")
        for i, s in enumerate(data_siswa, start=1):
            print(f"{i}. {s['nama']} - {s['kelas']}")
# ---------- UPDATE ----------
def edit_data():
    lihat_data()
    if len(data_siswa) > 0:
        try:
            nomor = int(input("Pilih nomor data: ")) - 1
            if 0 <= nomor < len(data_siswa):
                nama = input("Nama baru: ")
                kelas = input("Kelas baru: ")
                data_siswa[nomor]["nama"] = nama
                data_siswa[nomor]["kelas"] = kelas
                print("Data berhasil diupdate!")
            else:
                print("Nomor tidak valid.")
        except ValueError:
            print("Input harus berupa angka.")
# ---------- DELETE ----------
def hapus_data():
    lihat_data()
    if len(data_siswa) > 0:
        try:
            nomor = int(input("Pilih nomor yang ingin dihapus: ")) - 1
            if 0 <= nomor < len(data_siswa):
                data_siswa.pop(nomor)
                print("Data berhasil dihapus!")
            else:
                print("Nomor tidak valid.")
        except ValueError:
            print("Input harus berupa angka.")
# ---------- MENU ----------
def menu():
    while True:
        print("\n===== MENU UTAMA =====")
        print("1. Tambah Data")
        print("2. Lihat Data")
        print("3. Edit Data")
        print("4. Hapus Data")
        print("5. Logout / Keluar")
        pilih = input("Pilih menu: ")
        if pilih == "1":
            tambah_data()
        elif pilih == "2":
            lihat_data()
        elif pilih == "3":
            edit_data()
        elif pilih == "4":
            hapus_data()
        elif pilih == "5":
            print("Logout berhasil.")
            break
        else:
            print("Menu tidak tersedia!")
# ---------- PROGRAM UTAMA ----------
login()
menu()
print("Program selesai.")