import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("127.0.0.1", 9003))
server.listen(1)
print("Server dang cho ket noi")

conn, addr = server.accept()
print("Ket noi tu:", addr)

try: 
    while True:
        data = conn.recv(1024)
        if not data: 
            break
        msg = data.decode("utf-8")

        if msg == "\quit": 
            break

        rep = input("Server: ")
        conn.sendall(rep.encode("utf-8"))
        if rep == "\quit": 
            break
except (ConnectionError, BrokenPipeError): 
    print("Mat ket noi dot ngot")
finally: 
    conn.close()
    server.close()

    