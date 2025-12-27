import requests
from config.config import VT_API_KEY, VT_BASE_URL

HEADERS = {"x-apikey": VT_API_KEY}

def fetch_vt_data(url: str) -> dict:
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)

        if response.status_code == 401:
            return {"error": "Invalid API key"}

        if response.status_code == 429:
            return {"error": "Rate limit exceeded"}

        if response.status_code != 200:
            return {"error": f"HTTP error {response.status_code}"}

        return response.json()

    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

def scan_ip(ip):
    return fetch_vt_data(f"{VT_BASE_URL}/ip_addresses/{ip}")

def scan_domain(domain):
    return fetch_vt_data(f"{VT_BASE_URL}/domains/{domain}")

def scan_hash(file_hash):
    return fetch_vt_data(f"{VT_BASE_URL}/files/{file_hash}")
