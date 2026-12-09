import socket
# name = socket.gethostname()
# # name = "abc.invalid"
# try: 
#     ip = socket.gethostbyname(name)
# except socket.gaierror: 
#     try: 
#         ip = socket.gethostbyname(name + ".local")
#     except socket.gaierror:
#         ip = None

# print("Hostname:", name)
# if ip is None:
#     print("Khong phan giai duoc ten may")
# else:
#     print("IPv4:", ip)

ipv4 = set()
ipv6 = set()
res = socket.getaddrinfo("google.com", None)
for dong in res:
    if dong[0] == socket.AF_INET:
        ipv4.add(dong[4][0])
    elif dong[0] == socket.AF_INET6:
        ipv6.add(dong[4][0])

ipv4_sorted = sorted(ipv4)
ipv6_sorted = sorted(ipv6)
print(ipv4_sorted)
print(ipv6_sorted)