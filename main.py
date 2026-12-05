import requests

def ambil_user(username):
    url = f"https://api.github.com/users/{username}"
    try:
        respons = requests.get(url, timeout=10)
        if respons.status_code == 200:
            return respons.json()
        return None
    except requests.RequestException:
        return None

def tampilkan_profil(data):
    print("\n=== Profil GitHub ===")
    print(f"Username       : {data.get('login')}")
    print(f"Nama           : {data.get('name') or '-'}")
    print(f"Public Repos   : {data.get('public_repos')}")
    print(f"Followers      : {data.get('followers')}")
    print(f"Following      : {data.get('following')}")
    print(f"Akun Dibuat    : {data.get('created_at')}")

if __name__ == "__main__":
    username = input("Masukkan username GitHub: ").strip()
    profil = ambil_user(username)

    if profil is None:
        print(f"Error: User '{username}' tidak ditemukan atau gagal terhubung ke API.")
    else:
        tampilkan_profil(profil)