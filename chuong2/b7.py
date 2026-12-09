import requests

url = input("Nhap url: ").strip()

try: 
    r = requests.get(url, timeout=5)
    print("Status code:", r.status_code)
    print("URL:", r.url)
    if "json" in r.headers.get("Content-Type", ""):
        print("Header:", r.headers.get("Content-Type", ""))
        print("Response la json")
    else:
        print("Response khong phai la json")
    print("Server:", r.headers.get("Server", "Khong co"))
    print("Length:", len(r.text))
    print("Body:", r.text[:200])
except requests.exceptions.ConnectionError:
    print("Khong ket noi duoc toi server")
except requests.exceptions.InvalidSchema:
    print("URL khong hop le")
except requests.exceptions.Timeout:
    print("Qua thoi gian")
except requests.exceptions.RequestException as e:
    print("Loi khac:", e)