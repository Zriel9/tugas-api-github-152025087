import requests

BASE_URL = "http://127.0.0.1:5000/mahasiswa"
TIMEOUT = 10

def ambil_semua():
    try:
        respons = requests.get(BASE_URL, timeout=TIMEOUT)
        if respons.status_code == 200:
            data = respons.json()
            if not data:
                print("\n[Info] Data mahasiswa masih kosong.")
                return
            print("\n=== DAFTAR MAHASISWA ===")
            print(f"{'ID':<4} | {'NIM':<12} | {'Nama':<20} | {'Jurusan':<15}")
            print("-" * 58)
            for mhs in data:
                print(f"{mhs['id']:<4} | {mhs['nim']:<12} | {mhs['nama']:<20} | {mhs['jurusan']:<15}")
        else:
            print(f"\n[Error] Gagal mengambil data. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"\n[Koneksi Gagal] Pastikan server app.py sudah berjalan! Detail: {e}")

def ambil_satu(id_mhs):
    try:
        respons = requests.get(f"{BASE_URL}/{id_mhs}", timeout=TIMEOUT)
        if respons.status_code == 200:
            mhs = respons.json()
            print("\n=== DETAIL MAHASISWA ===")
            print(f"ID      : {mhs['id']}")
            print(f"NIM     : {mhs['nim']}")
            print(f"Nama    : {mhs['nama']}")
            print(f"Jurusan : {mhs['jurusan']}")
        elif respons.status_code == 404:
            print(f"\n[404] Data mahasiswa dengan ID {id_mhs} tidak ditemukan.")
        else:
            print(f"\n[Error] Terjadi kesalahan. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"\n[Koneksi Gagal] Pastikan server app.py sudah berjalan! Detail: {e}")

def tambah_data():
    print("\n=== TAMBAH MAHASISWA ===")
    nama = input("Masukkan Nama    : ").strip()
    nim = input("Masukkan NIM     : ").strip()
    jurusan = input("Masukkan Jurusan : ").strip()

    payload = {
        "nama": nama,
        "nim": nim,
        "jurusan": jurusan if jurusan else "Informatika"
    }

    try:
        respons = requests.post(BASE_URL, json=payload, timeout=TIMEOUT)
        if respons.status_code == 201:
            mhs = respons.json()
            print(f"\n[Sukses] Mahasiswa '{mhs['nama']}' berhasil ditambahkan dengan ID {mhs['id']}.")
        elif respons.status_code == 400:
            pesan = respons.json().get("pesan", "Input tidak valid")
            print(f"\n[400 Bad Request] Gagal menambah data: {pesan}")
        else:
            print(f"\n[Error] Gagal menambah data. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"\n[Koneksi Gagal] Pastikan server app.py sudah berjalan! Detail: {e}")

def hapus_data(id_mhs):
    try:
        respons = requests.delete(f"{BASE_URL}/{id_mhs}", timeout=TIMEOUT)
        if respons.status_code == 200:
            pesan = respons.json().get("pesan", "Data berhasil dihapus")
            print(f"\n[Sukses] {pesan}")
        elif respons.status_code == 404:
            print(f"\n[404] Data mahasiswa dengan ID {id_mhs} tidak ditemukan.")
        else:
            print(f"\n[Error] Gagal menghapus data. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"\n[Koneksi Gagal] Pastikan server app.py sudah berjalan! Detail: {e}")

def main():
    while True:
        print("\n===============================")
        print("   MENU CLIENT API MAHASISWA   ")
        print("===============================")
        print("1. Lihat semua mahasiswa (GET)")
        print("2. Cari mahasiswa berdasarkan id (GET)")
        print("3. Tambah mahasiswa (POST)")
        print("4. Hapus mahasiswa (DELETE)")
        print("5. Keluar")
        
        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            ambil_semua()
        elif pilihan == "2":
            id_input = input("Masukkan ID mahasiswa: ").strip()
            if id_input.isdigit():
                ambil_satu(int(id_input))
            else:
                print("\n[Input Salah] ID harus berupa angka.")
        elif pilihan == "3":
            tambah_data()
        elif pilihan == "4":
            id_input = input("Masukkan ID mahasiswa yang akan dihapus: ").strip()
            if id_input.isdigit():
                hapus_data(int(id_input))
            else:
                print("\n[Input Salah] ID harus berupa angka.")
        elif pilihan == "5":
            print("\nProgram selesai. Terima kasih!")
            break
        else:
            print("\n[Input Salah] Pilihan tidak tersedia, silakan pilih 1-5.")

if __name__ == "__main__":
    main()