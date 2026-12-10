# th02/th02_client.py
import requests

URL = "http://127.0.0.1:8001/api/devices"

def nhap(cau_hoi):
    while True:
        s = input(cau_hoi).strip()
        if s:
            return s
        print("Khong duoc de trong")

def in_ds(data):
    print(f"So thiet bi: {data['count']}")
    for d in data["devices"]:
        print(f"{d['id']} | {d['name']} | {d['type']} | {d['ip']} | {d['status']}")

def gui(method, **kwargs):                       # gói try/except dùng chung cho mọi request
    try:
        r = requests.request(method, URL, timeout=5, **kwargs)
        print("HTTP", r.status_code)
        return r
    except requests.exceptions.RequestException:
        print("Khong ket noi duoc Server")
        return None

while True:
    print("\n1. Xem tat ca  2. Tim theo loai/ma  3. Them thiet bi  4. Tong so  0. Thoat")
    chon = input("Chon: ").strip()

    if chon == "0":
        break
    elif chon == "1":
        r = gui("GET")
        if r is not None:
            in_ds(r.json())
    elif chon == "2":
        kieu = input("Tim theo (type/id): ").strip()
        if kieu not in ("type", "id"):
            print("Chi duoc nhap type hoac id")
            continue
        gia_tri = nhap(f"Nhap {kieu}: ")
        r = gui("GET", params={kieu: gia_tri})
        if r is not None:
            data = r.json()
            if data["count"] == 0:
                print("Khong tim thay")
            else:
                in_ds(data)
    elif chon == "3":
        moi = {t: input(f"{t}: ").strip() for t in ["id", "name", "type", "ip", "status"]}
        r = gui("POST", json=moi)
        if r is not None:
            print(r.json())
    elif chon == "4":
        r = gui("GET")
        if r is not None:
            print("Tong so thiet bi:", r.json()["count"])
    else:
        print("Lua chon khong hop le")