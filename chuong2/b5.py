import requests

url = input("Nhap url: ")

try: 
    r = requests.get(url, timeout=5)
    if r.status_code != 200:
        print(f"HTTP {r.status_code} - khong lay duoc du lieu")
    else: 
        print(r.status_code)
        data = r.json()
        print(data["lop"])
        print(data["si_so"])
        for x in data["sinh_vien"]:
            # print(x)
            code = x["id"]
            name = x["ten"]
            score = x["diem"]
            print(f"Ma: {code} - Ten: {name} - Diem: {score}")
except requests.exceptions.JSONDecodeError:
    print("Khong phai json")
except requests.exceptions.RequestException as e:
    print("Loi:", e)
# print(type(data))
# print(data["sinh_vien"][1]["diem"])