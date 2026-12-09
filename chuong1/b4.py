import socket

while True:
    host = input("Nhap host: ").strip()
    if host == "":
        print("Khong duoc de trong")
        continue
    break

while True:
    try:
        port = input("Nhap port: ").strip()
        port = int(port)
        if port < 1 or port > 65535:
            print("Port khong hop le")
            continue
        break
    except ValueError:
        print("Port phai la so nguyen")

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
