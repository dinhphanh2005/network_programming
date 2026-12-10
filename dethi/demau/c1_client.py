import requests

url = "http://127.0.0.1:8000/temperature"

while True:
    s = input("Nhap do C (q de thoat): ").strip()

    if s.lower() == "q":
        break

    try: 
        c = float(s)
    except ValueError: 
        print("Nhap so")
        continue

    try: 
        r = requests.get(url, params={"c": s}, timeout=5)
        print("Status code:", r.status_code)
        data = r.json()
        if r.status_code == 200:
            print(f"C = {data["c"]}, F = {data["f"]}")
        else:
            print(data["error"])
    except requests.exceptions.ConnectionError:
        print("Khong ket noi duoc server")