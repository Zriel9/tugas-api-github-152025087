from flask import Flask, jsonify, request

app = Flask(__name__)

# Data awal mahasiswa
mahasiswa = [
    {"id": 1, "nama": "Budi", "nim": "152024001", "jurusan": "Informatika"},
    {"id": 2, "nama": "Sari", "nim": "152024002", "jurusan": "Informatika"},
]

# Helper untuk mencari mahasiswa berdasarkan ID
def cari_mahasiswa(id_mhs):
    for mhs in mahasiswa:
        if mhs["id"] == id_mhs:
            return mhs
    return None

# 1. GET /mahasiswa - Menampilkan semua data
@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
    return jsonify(mahasiswa), 200

# 2. GET /mahasiswa/<id> - Menampilkan satu data
@app.route("/mahasiswa/<int:id_mhs>", methods=["GET"])
def detail_mahasiswa(id_mhs):
    mhs = cari_mahasiswa(id_mhs)
    if mhs is None:
        return jsonify({"pesan": "Mahasiswa tidak ditemukan"}), 404
    return jsonify(mhs), 200

# 3. POST /mahasiswa - Menambah data baru
@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data = request.get_json()
    
    # Validasi input nama dan nim tidak boleh kosong
    if not data or not data.get("nama") or not data.get("nim"):
        return jsonify({"pesan": "Nama dan NIM wajib diisi"}), 400

    # Generate ID otomatis (ID terakhir + 1)
    id_baru = mahasiswa[-1]["id"] + 1 if mahasiswa else 1

    mhs_baru = {
        "id": id_baru,
        "nama": data["nama"].strip(),
        "nim": data["nim"].strip(),
        "jurusan": data.get("jurusan", "Informatika").strip()
    }
    mahasiswa.append(mhs_baru)
    return jsonify(mhs_baru), 201

# 4. PUT /mahasiswa/<id> - Memperbarui data
@app.route("/mahasiswa/<int:id_mhs>", methods=["PUT"])
def update_mahasiswa(id_mhs):
    mhs = cari_mahasiswa(id_mhs)
    if mhs is None:
        return jsonify({"pesan": "Mahasiswa tidak ditemukan"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"pesan": "Data JSON tidak valid"}), 400

    # Update field jika dikirim di body request
    if "nama" in data and data["nama"].strip():
        mhs["nama"] = data["nama"].strip()
    if "nim" in data and data["nim"].strip():
        mhs["nim"] = data["nim"].strip()
    if "jurusan" in data and data["jurusan"].strip():
        mhs["jurusan"] = data["jurusan"].strip()

    return jsonify(mhs), 200

# 5. DELETE /mahasiswa/<id> - Menghapus data
@app.route("/mahasiswa/<int:id_mhs>", methods=["DELETE"])
def hapus_mahasiswa(id_mhs):
    mhs = cari_mahasiswa(id_mhs)
    if mhs is None:
        return jsonify({"pesan": "Mahasiswa tidak ditemukan"}), 404

    mahasiswa.remove(mhs)
    return jsonify({"pesan": f"Data mahasiswa ID {id_mhs} berhasil dihapus"}), 200

if __name__ == "__main__":
    app.run(debug=True)