import requests

def nhap(cau_hoi):
    while True:
        ten = input(cau_hoi).strip()
        if ten == "":
            print("Khong duoc de trong")
            continue
        return ten

def nhap_so_trang(): 
    while True: 
        try: 
            page = input("Nhap so trang: ").strip()
            page = int(page)
            if page <= 0: 
                print("Trang phai la so nguyen duong")
                continue
            return page
        except ValueError: 
            print("Trang phai la so nguyen duong")

def in_response(r):
    print(r.status_code)
    print(r.headers.get("Content-Type", ""))
    print(r.text[:200])
    
def get_url():
    url = nhap("Nhap url: ")
    try: 
        r = requests.get(url, timeout=5)
        in_response(r)
    except requests.exceptions.RequestException as e:
        print("Loi:", e)

def get_param():
    url = nhap("Nhap url: ")
    keyword = nhap("Nhap tu khoa: ")
    trang = nhap_so_trang()
    params = {
        "q": keyword,
        "page": trang
    }
    try: 
        r = requests.get(url, params=params, timeout=5)
        in_response(r)
    except requests.exceptions.RequestException as e:
        print("Loi:", e)

def post_form():
    url = nhap("Nhap url: ")
    name = nhap("Nhap ten: ")
    lop = nhap("Nhap lop: ")

    payload = {
        "name": name,        
        "class": lop,       
    }

    try: 
        r = requests.post(url, data=payload, timeout=5)
        in_response(r)
    except requests.exceptions.RequestException as e:
        print("Loi:", e)

def post_json():
    url = nhap("Nhap url: ")
    name = nhap("Nhap ten: ")
    lop = nhap("Nhap lop: ")
    
    payload = {
        "name": name,        
        "class": lop,       
    }
    
    try: 
        r = requests.post(url, json=payload, timeout=5)
        in_response(r)
    except requests.exceptions.RequestException as e:
        print("Loi:", e)

while True:
    print("1. GET URL")
    print("2. GET PARAMS")
    print("3. POST FORM")
    print("4. POST JSON")
    print("0. Thoat")
    choice = input("Nhap lua chon: ").strip()

    if choice == "0": 
        print("Tam biet")
        break

    if choice == "1":
        get_url()
    elif choice == "2": 
        get_param()
    elif choice == "3": 
        post_form()
    elif choice == "4":
        post_json()
    else: 
        print("Khong co chuc nang nay")