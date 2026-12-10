import socket

HOST, PORT = "127.0.0.1", 9000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(1)
print(f"Server dang chay tai {HOST}:{PORT}")

while True:
    conn, addr = server.accept()
    print("Client ket noi:", addr)

    while True:
        data = conn.recv(1024).decode().strip()
        if not data or data.upper() == "EXIT":
            break
        try: 
            a, b = data.split()
            a, b = int(a), int(b)
        except ValueError: 
            conn.sendall("Loi: a, b phai la so nguyen".encode())
            continue
        tong = a + b
        hieu = a - b
        tich = a * b
        lon_nhat = max(a, b)
        res = f"Tong = {tong}, Hieu = {hieu}, Tich = {tich}, Max = {lon_nhat}"
        conn.sendall(res.encode())

    conn.close()
    print("Client da ngat:", addr)