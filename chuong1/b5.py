import socket

host = "example.com"
request = "GET /khong_ton_tai.html HTTP/1.1\r\nHost: example.com\r\nConnection: close\r\n\r\n"
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((host, 80))
s.sendall(request.encode())

response = s.recv(4096).decode(errors="ignore")
print(response[:500])
s.close()