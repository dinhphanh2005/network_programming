scenarios = {
    "1": ("truyen file", "tcp vi file can day du goi tin, neu mat 1 goi tin thi file se bi hong"),
    "2": ("dns query", "udp vi dns la truy van nho, chi can 1 cau hoi va 1 cau tra loi. neu dung tcp thi se phai thiet lap ket noi truoc, nhu vay ton thoi gian hon. neu mat goi thi client hoi lai la xong"),
    "3": ("truyen du lieu can dung thu tu", "tcp vi can dung thu tu cua du lieu"),
    "4": ("boardcast trong LAN", "udp vi udp khong can ket noi nen gui duoc toi dia chi boardcast")
}

while True:
    print("Menu tinh huong")
    for num, (name, why) in scenarios.items():
        print(f"{num}. {name}")
    print("0. Thoat")
    s = input("Nhap tinh huong: ").strip()
    if s == "0":
        print("Tam biet")
        break

    if s in scenarios: 
        name, why = scenarios[s]
        print(f"Tinh huong: {name}")
        print(f"Ly do: {why}")
    else: 
        print("Khong co tinh huong nay")