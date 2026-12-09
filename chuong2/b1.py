import requests

url = input("Nhap url: ").strip()
try:
    r = requests.get(url, timeout=5)
    print("Status code:", r.status_code)
    print("Header:", r.headers["Content-Type"])
    print("Length:", len(r.content))
except requests.exceptions.ConnectionError:
    print("Khong ket noi duoc toi server")
except requests.exceptions.InvalidSchema:
    print("URL khong hop le")
except requests.exceptions.Timeout:
    print("Qua thoi gian")
except requests.exceptions.RequestException as e:
    print("Loi khac:", e)