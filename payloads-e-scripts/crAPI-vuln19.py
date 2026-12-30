import urllib.request
BASE = "http://127.0.0.1:8888"
for p in ["/.env", "/static/../.env"]:
    with urllib.request.urlopen(BASE + p, timeout=10) as r: print(p, r.status, r.read().decode()[:400])
