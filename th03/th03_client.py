import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try: 
    client.connect(("127.0.0.1", 9003))
    print("Ket noi thanh cong")
except ConnectionRefusedError: 
    print("Khong ket noi duoc")
    raise SystemExit

try: 
    while True:
        msg = input("Client: ")
        client.sendall(msg.encode("utf-8"))
        if msg == "\quit": 
            break
        
        data = client.recv(1024)
        if not data: 
            print("Server da ngat ket noi")
            break
        rep = data.decode("utf-8")
        print("Server:", rep)
        if rep == "\quit": 
            break
except (ConnectionResetError, BrokenPipeError):
    print("Mat ket noi dot ngot")
finally:
    client.close()