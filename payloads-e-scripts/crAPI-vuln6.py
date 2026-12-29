import json, urllib.request, urllib.error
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
tok = json.loads(req("/identity/api/auth/login", "POST", {"email": "teste@teste.com", "password": "!123Qwerty"})[1])["token"]
s, b = req("/community/api/v2/community/posts/recent?limit=30&offset=0", token=tok)
for p in json.loads(b).get("posts", []):
    a = p.get("author") or {}
    vid = a.get("vehicleid")
    if vid:
        s2, b2 = req("/identity/api/v2/vehicle/" + vid + "/location", token=tok)
        print(a.get("email"), vid, "->", s2, b2[:200])
