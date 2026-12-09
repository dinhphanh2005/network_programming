import socket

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
