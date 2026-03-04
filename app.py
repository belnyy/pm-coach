import requests

r = requests.get("https://api.github.com")
print("status:", r.status_code)
print("server:", r.headers.get("server"))
