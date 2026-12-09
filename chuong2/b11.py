import requests
def nhap(cau_hoi):
    while True:
        ten = input(cau_hoi).strip()
        if ten == "":
            print("Khong duoc de trong")
            continue
        return ten

def nhap_cac_cap(ten_loai):
    res = {}
    while True:
        name = input(f"Nhap ten {ten_loai}: ").strip()
        if name == "":
            break
        value = input(f"Nhap gia tri {ten_loai}: ").strip()
        res[name] = value

    return res

# print(nhap_cac_cap("header"))

def in_response(r):
    print(r.status_code)
    for name, value in r.headers.items(): 
        print(f"{name}: {value}")
    print(r.text[:500])

def luu_body(r):
    with open("result.txt", "w", encoding="utf-8") as f:
        f.write(r.text)

    print("Da luu vao result.txt")

while True:
    r = None
    url = nhap("Nhap url: ").strip()
    print("Nhap 0 de thoat")
    print("1. GET")
    print("2. POST")
    choice = input("Nhap lua chon: ").strip()
    if choice == "0": 
        print("Tam biet")
        break

    headers = nhap_cac_cap("header")
    if choice == "1":
        params = nhap_cac_cap("query param")
        try: 
            r = requests.get(url, params=params, headers=headers, timeout=5)
        except requests.exceptions.RequestException as e:
            print("Loi:", e)
    elif choice == "2":
        form = input("JSON hay Form?: ").strip()
        body = nhap_cac_cap("truong du lieu")
        try: 
            if form.lower() == "json":
                r = requests.post(url, json=body, headers=headers, timeout=5)
            else:
                r = requests.post(url, data=body, headers=headers, timeout=5)
        except requests.exceptions.RequestException as e:
            print("Loi:", e)
    else: 
        print("Khong co lua chon nay")

    if r is None: 
        continue
    else: 
        in_response(r)

    save = input("Luu body?: ")
    if save == "y": 
        luu_body(r)
    else: 
        print("Khong luu")