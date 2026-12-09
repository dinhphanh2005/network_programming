import socket

while True:
    hostname = input("Nhap hostname: ").strip()
    if hostname == "":
        print("Khong duoc de trong")
        continue
    break

ports = []

while len(ports) < 3:
    try: 
        port = input("Nhap port: ")
        port = int(port)
        if port < 1 or port > 65535: 
            print("Port khong hop le")
            continue
        ports.append(port)
    except ValueError: 
        print("Port phai la so nguyen")

print("Port     | Trang thai")
for port in ports: 
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(3)
    res = None
    try: 
        res = s.connect_ex((hostname, port))
    except socket.gaierror: 
        pass
    finally: 
        s.close()

    if res == 0: 
        print(f"{port:<8} | Ket noi TCP thanh cong")
    else:
        print(f"{port:<8} | Ket noi TCP khong thanh cong")
