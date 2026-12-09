import socket

while True:
    domain = input("Nhap hostname/domain: ").strip()
    if domain == "":
        print("Khong duoc de trong domain")
        continue
    break

while True:
    try:
        port_s = input("Nhap port: ").strip()
        port = int(port_s)
        if port < 1 or port > 65535:
            print("Khong hop le!")
            continue
        break
    except ValueError:
        print("Nhap lai port")

ip = None
try: 
    ip = socket.gethostbyname(domain)
except socket.gaierror:
    try: 
        if "." not in domain:
            ip = socket.gethostbyname(domain + ".local")
    except socket.gaierror:
        ip = None



print("Domain:", domain)
print("Port:", port)
if ip is None:
    print("Khong phan gia duoc ip")
else: 
    print("IPv4:", ip)
    print(f"Endpoint: {ip}:{port}")

