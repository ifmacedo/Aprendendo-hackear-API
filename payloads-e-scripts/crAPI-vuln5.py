import urllib.request, urllib.error
BASE = "http://127.0.0.1:8888"
for oid in range(1, 6):
    req = urllib.request.Request(BASE + f"/workshop/api/shop/orders/{oid}", headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r: print(oid, r.status, r.read().decode()[:300])
    except urllib.error.HTTPError as e: print(oid, e.code, e.read().decode()[:200])
