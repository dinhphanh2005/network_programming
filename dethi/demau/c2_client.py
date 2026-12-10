import socket

HOST, PORT = "127.0.0.1", 9000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try: 
    client.connect((HOST, PORT))
except ConnectionRefusedError: 
    print("Khong ket noi duoc server")
    exit()

while True:
    a = input("Nhap a (EXIT de thoat): ").strip()
    if a.upper() == "EXIT": 
        client.sendall("EXIT".encode())
        break

    b = input("Nhap b: ").strip()

    try: 
        int(a)
        int(b)
    except ValueError: 
        print("a, b phai la so nguyen")
        continue

    res = f"{a} {b}"
    client.sendall(res.encode())

    data = client.recv(1024)
    if not data: 
        print("Server da ngat ket noi")
        break
    rep = data.decode("utf-8")
    print("Ket qua:", rep)

client.close()
print("Da dong ket noi")