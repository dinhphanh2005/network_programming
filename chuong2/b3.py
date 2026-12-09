import requests

header = {
    "User-Agent": "UTC-Network-Client/1.0", 
    "Accept": "application/json"
}

url = input("Nhap url: ")
r = requests.get(url, headers=header, timeout=5)
print(r.request.headers)