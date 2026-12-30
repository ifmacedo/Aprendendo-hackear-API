import json, urllib.request
BASE = "http://127.0.0.1:8888"
def get(path, token=None):
    h = {"Accept": "application/json"}
    if token: h["Authorization"] = "Bearer " + token
    with urllib.request.urlopen(urllib.request.Request(BASE + path, headers=h), timeout=10) as r: return r.status, r.read().decode()
def post(path, body):
    r = urllib.request.Request(BASE + path, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "Accept": "application/json"}, method="POST")
    with urllib.request.urlopen(r, timeout=10) as resp: return resp.status, resp.read().decode()
tok = json.loads(post("/identity/api/auth/login", {"email": "teste@teste.com", "password": "!123Qwerty"})[1])["token"]
print("posts:", get("/community/api/v2/community/posts/recent?limit=5&offset=0", tok)[1][:500])
print("mechanics:", get("/workshop/api/mechanic", tok)[1][:400])
print("order 1:", get("/workshop/api/shop/orders/1")[1][:500])
