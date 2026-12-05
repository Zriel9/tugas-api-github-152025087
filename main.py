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