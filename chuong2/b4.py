import requests

url = input("Nhap url: ")
r1 = requests.post(url, data={"name": "dp", "class": "CNTT4"}, timeout=5)   # dạng form
r2 = requests.post(url, json={"name": "dp", "class": "CNTT4"}, timeout=5)   # dạng JSON
print(r1.request.headers["Content-Type"])
print(r1.request.body)

print(r2.request.headers["Content-Type"])
print(r2.request.body)