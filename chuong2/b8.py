import requests

url = "https://httpbin.org/get"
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

while True:
    print("1. Gui request")
    print("0. Thoat")
    choice = input("Nhap lua chon: ").strip()
    if choice == "0": 
        print("Tam biet")
        break
    if choice == "1": 
        while True:
            keyword = input("Nhap tu khoa: ").strip()
            if keyword == "": 
                print("Khong duoc de trong")
                continue
            break
        
        trang = nhap_so_trang()
        params = {
            "q": keyword,
            "page": trang
        }
        try: 
            r = requests.get(url, params=params, timeout=5)
            print(r.url)
            print(r.json()["args"])
        except requests.exceptions.RequestException as e:
            print("Loi:", e)
        