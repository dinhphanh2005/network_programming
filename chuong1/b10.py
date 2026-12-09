import socket

while True: 
    print("Menu")
    print("1. Xem hostname/IP")
    print("2. Phan giai domain")
    print("3. Kiem tra TCP Port")
    print("4. Gui HTTP GET")
    print("0. Thoat")

    choice = input("Nhap lua chon: ")
    if choice == "0": 
        print("Tam biet")
        break
    if choice == "1": 
        hostname = socket.gethostname()
        try:
            ipv4 = socket.gethostbyname(hostname)
        except socket.gaierror: 
            try:
                ipv4 = socket.gethostbyname(hostname + ".local")
            except socket.gaierror:
                ipv4 = None

        if ipv4 is None: 
            print("Khong phan gia duoc ten nay")
        else: 
            print("Hostname local: ", hostname)
            print("IPv4: ", ipv4)

    if choice == "2": 
        while True: 
            host = input("Nhap host: ").strip()
            if host == "": 
                print("Khong duoc de trong")
                continue
            break

        while True: 
            try: 
                port = input("Nhap port: ")
                port = int(port)
                if port < 1 or port > 65535: 
                    print("Port khong hop le")
                    continue
                break
            except ValueError: 
                print("Port phai la so nguyen duong")

        ip = None
        try: 
            ip = socket.gethostbyname(host)
        except socket.gaierror:
            try: 
                if "." not in host:
                    ip = socket.gethostbyname(host + ".local")
            except socket.gaierror:
                ip = None

        if ip is None: 
            print("Khong phan giai duoc")
        else: 
            print("IP: ", ip)

    if choice == "3":
        while True: 
            host = input("Nhap host: ").strip()
            if host == "": 
                print("Khong duoc de trong")
                continue
            break
        
        while True: 
            try: 
                port = input("Nhap port: ")
                port = int(port)
                if port < 1 or port > 65535: 
                    print("Port khong hop le")
                    continue
                break
            except ValueError: 
                print("Port phai la so nguyen duong")

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(3)

        result = None
        try:
            result = s.connect_ex((host, port))
        except socket.gaierror:
            pass
        finally: 
            s.close()


        print("Host:", host)
        print("Port:", port)
        if result == 0:
            print("Ket noi TCP thanh cong")
        elif result is None:
            print("Phan giai that bai")
        else: 
            print("Khong ket noi duoc")

    if choice == "4": 
        while True: 
            host = input("Nhap host: ").strip()
            if host == "": 
                print("Khong duoc de trong")
                continue
            break

        path = input("Nhap path: ").strip().lstrip("/")
        request = f"GET /{path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
        print(repr(request))
        choice = input("Gui request? ")
        if choice == "y": 
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(3)
            try: 
                s.connect((host, 80))
                s.sendall(request.encode())
                response = s.recv(4096).decode(errors="ignore")
                print(response[:500])
            except socket.gaierror: 
                print("Khong phan giai duoc")
            finally:
                s.close()
        else: 
            print("Khong gui")
