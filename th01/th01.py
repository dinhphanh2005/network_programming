import socket
import time
import urllib.request, urllib.error

def nhap(cau_hoi):
    while True:
        ten = input(cau_hoi).strip()
        if ten == "":
            print("Khong duoc de trong")
            continue
        return ten

def nhap_port(cau_hoi):
    while True:
        try: 
            port = input(cau_hoi).strip()
            port = int(port)
            if port < 1 or port > 65535: 
                print("Port khong hop le")
                continue
            break
        except ValueError: 
            print("Port phai la so nguyen")

    return port

def tra_dns(hostname):
    ipv4 = set()
    ipv6 = set()
    try:
        res = socket.getaddrinfo(hostname, None)
        for dong in res: 
            if dong[0] == socket.AF_INET:
                ipv4.add(dong[4][0])
            elif dong[0] == socket.AF_INET6:
                ipv6.add(dong[4][0])
        ipv4 = sorted(ipv4)
        ipv6 = sorted(ipv6)
        return ipv4, ipv6
    except socket.gaierror:
        return None

def kiem_tra_tcp(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(3)

    res = None
    ms = None
    try: 
        start = time.perf_counter()
        res = s.connect_ex((host, port))
        ms = (time.perf_counter() - start) * 1000
    except socket.gaierror:
        pass
    finally:
        s.close()

    return res, ms

def kiem_tra_http(url):
    content = {
        "status": None, 
        "content_type": None, 
        "content_length": None, 
        "ms": None, 
        "loi": None
    }
    
    if not url.startswith(("http://", "https://")):
        content["loi"] = "URL khong hop le"
        return content
    try: 
        start = time.perf_counter()
        with urllib.request.urlopen(url, timeout=5) as res:
            status = res.status
            content["status"] = status
            content["content_type"] = res.headers.get("Content-Type", "")
            content["content_length"] = res.headers.get("Content-Length")
            content["ms"] = (time.perf_counter() - start) * 1000
    except urllib.error.HTTPError as e:
        content["status"] = e.code
        content["ms"] = (time.perf_counter() - start) * 1000
    except urllib.error.URLError as e:
        content["loi"] = f"Khong ket noi duoc: {e.reason}"
    except ValueError as e: 
        content["loi"] = f"URL khong hop le"
    except TimeoutError as e:
        content["loi"] = f"Qua thoi gian cho"

    return content

def in_res(res):
    if res["loi"] is not None: 
        print("Loi:", res["loi"])
        return
    
    print("Status:", res["status"])
    if res["content_type"] is None: 
        print("Content Type: khong co")
    else: 
        print("Content Type:", res["content_type"])
    if res["content_length"] is None: 
        print("Content Length: khong co")
    else: 
        print("Content Length:", res["content_length"])
    print(f"Thoi gian: {res['ms']:.1f}ms")

from datetime import datetime      

def tong_hop(host, port, url):
    return {
        "thoi_diem": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "host": host, "port": port, "url": url,
        "dns": tra_dns(host),
        "tcp": kiem_tra_tcp(host, port),
        "http": kiem_tra_http(url),
    }

def tao_bao_cao(res):
    dong = []
    dong.append("===== BAO CAO KIEM TRA =====")
    dong.append(f"Thoi diem: {res['thoi_diem']}")
    dong.append(f"Host: {res['host']} | Port: {res['port']} | URL: {res['url']}")

    # DNS
    if res["dns"] is None:
        dong.append("DNS: khong phan giai duoc")
    else:
        v4, v6 = res["dns"]
        dong.append(f"DNS IPv4: {', '.join(v4) if v4 else 'khong co'}")
        dong.append(f"DNS IPv6: {', '.join(v6) if v6 else 'khong co'}")

    # TCP
    ma, ms = res["tcp"]
    if ma is None:
        dong.append("TCP: khong phan giai duoc host")
    elif ma == 0:
        dong.append(f"TCP {res['port']}: ket noi thanh cong ({ms:.1f} ms)")
    else:
        dong.append(f"TCP {res['port']}: khong ket noi duoc ({ms:.1f} ms)")

    # HTTP
    h = res["http"]
    if h["loi"] is not None:
        dong.append(f"HTTP: {h['loi']}")
    else:
        dong.append(f"HTTP status: {h['status']}")
        dong.append(f"HTTP Content-Type: {h['content_type'] or 'khong co'}")
        dong.append(f"HTTP thoi gian: {h['ms']:.1f} ms")

    return "\n".join(dong)

bao_cao_gan_nhat = None

while True:
    print("1. Tra DNS")
    print("2. Kiem tra TCP")
    print("3. Kiem tra phan hoi HTTP")
    print("4. Kiem tra tong hop")
    print("5. Luu bao cao")
    print("0. Thoat")
    choice = input("Chon lua chon: ").strip()
    if choice == "0": 
        print("Tam biet")
        break

    if choice == "1": 
        hostname = nhap("Nhap hostname: ")
        res = tra_dns(hostname)
        if res is None:
            print("Khong phan giai duoc")
        else: 
            v4, v6 = res
            print("IPv4:", v4)
            print("IPv6:", v6)
    elif choice == "2":
        hostname = nhap("Nhap hostname: ")
        port = nhap_port("Nhap port: ")
        result = kiem_tra_tcp(hostname, port)
        res, ms = result
        if res == 0: 
            print("Ket noi TCP thanh cong")
            print(f"Thoi gian {ms}ms")
        elif res is None:
            print("Phan giai that bai") 
            print("Thoi gian = 0")
        else: 
            print("Khong ket noi duoc")
            print(f"{ms:.1f}ms")
    elif choice == "3":
        url = nhap("Nhap url: ").strip()
        body = kiem_tra_http(url)
        in_res(body)
    elif choice == "4":
        host = nhap("Nhap hostname: ")
        port = nhap_port("Nhap port: ")
        url = nhap("Nhap url: ")
        bao_cao_gan_nhat = tao_bao_cao(tong_hop(host, port, url))
        print(bao_cao_gan_nhat)
    elif choice == "5":
        if bao_cao_gan_nhat is None:
            print("Chua co ket qua - hay chay chuc nang 4 truoc")
        else:
            with open("ketqua.txt", "w", encoding="utf-8") as f:
                f.write(bao_cao_gan_nhat)
            print("Da luu vao ketqua.txt")
