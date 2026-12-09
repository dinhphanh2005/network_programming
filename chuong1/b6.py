import socket

while True:
    print("Menu")
    print("1. Phan giai IP")
    print("0. Thoat")
    choice = input("Nhap lua chon: ")
    if choice == "0":
        print("Tam biet")
        break
    if choice == "1": 
        while True: 
            hostname = input("Nhap hostname: ").strip()
            if hostname == "":
                    print("Khong duoc de trong hostname")
                    continue
            break

        ip = None
        try: 
            ip = socket.gethostbyname(hostname)
        except socket.gaierror:
            try:
                if "." not in hostname:
                    ip = socket.gethostbyname(hostname + ".local")
            except socket.gaierror:
                ip = None
        if ip is None: 
            print("Khong phan giai duoc")
        else: 
            print("IP: ", ip)
    else: 
        print("Lua chon khong hop le, vui long thu lai")

