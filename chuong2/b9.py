import requests

while True:
    name = input("Nhap ten: ").strip()
    if name == "": 
        print("Khong duoc de trong")
        continue
    break

while True:
    sid = input("Nhap id: ").strip()
    if sid == "": 
        print("Khong duoc de trong")
        continue
    break

lop = input("Nhap class: ").strip()

url = "https://httpbin.org/status/500"

payload = {
    "name": name,        
    "class": lop,       
    "student_id": sid,  
    "diem": 8.5         
}

try: 
    r = requests.post(url, json=payload, timeout=5)
    print(r.status_code)
    if r.status_code == 200: 
        print(r.url)
        print(r.json()["json"])
    else: 
        print(f"HTPP {r.status_code} - server khong xu ly duoc")
except requests.exceptions.JSONDecodeError:
    print("Khong phai json")
except requests.exceptions.RequestException as e:
    print("Loi:", e) 
