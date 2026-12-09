import socket

while True:
    hostname = input("Nhap hostname: ").strip()
    if hostname == "": 
        print("Hostname khogn duoc de trong")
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

ip = None
try: 
    ip = socket.gethostbyname(hostname)
except socket.gaierror: 
    try: 
        if "." not in hostname: 
            ip = socket.gethostbyname(hostname + ".local")
    except socket.gaierror: 
        ip = None

print("Hostname: ", hostname)
if ip is None: 
    print("Khong phan giai duoc")
else: 
    print("IP:", ip)
    print("Port:", port)
    print(f"Endpoint: {ip}:{port}")