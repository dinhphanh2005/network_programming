import requests

params = {
    "q": "lập trình mạng",
    "page": 2
}

url = input("Nhap url: ").strip()
r = requests.get(url, params=params, timeout=5)
print(r.url)