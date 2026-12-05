# Tugas Praktikum: REST API, Git, dan GitHub

* **Nama:** Azriel Fadlilah Priantsyah
* **NIM:** 152025087

## Deskripsi Program
Program ini merupakan implementasi REST API sederhana menggunakan Python (Flask) untuk mengelola data mahasiswa (CRUD) yang disimpan dalam memori (`list` Python), disertai dengan program client berbasis terminal menggunakan library `requests`.

## Daftar Endpoint API

| Method | URL | Fungsi | Status Code |
| :--- | :--- | :--- | :--- |
| `GET` | `/mahasiswa` | Menampilkan semua data mahasiswa | `200` |
| `GET` | `/mahasiswa/<id>` | Menampilkan detail satu mahasiswa berdasarkan ID | `200`, `404` |
| `POST` | `/mahasiswa` | Menambahkan data mahasiswa baru melalui JSON body | `201`, `400` |
| `PUT` | `/mahasiswa/<id>` | Memperbarui data mahasiswa berdasarkan ID | `200`, `404` |
| `DELETE` | `/mahasiswa/<id>` | Menghapus data mahasiswa berdasarkan ID | `200`, `404` |

## Cara Menjalankan Program

1. **Clone repository dan masuk ke direktori proyek:**
   ```bash
   git clone [https://github.com/Zriel9/tugas-api-github-152025087.git](https://github.com/Zriel9/tugas-api-github-152025087.git)
   cd tugas-api-github-152025087