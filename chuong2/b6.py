import requests

s = requests.Session()
s.get("https://httpbin.org/cookies/set?sessionid=abc123", timeout=5)
print(s.cookies)
r = s.get("https://httpbin.org/cookies", timeout=5)
print(r.text)