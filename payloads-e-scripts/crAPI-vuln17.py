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
s, b = req("/workshop/api/merchant/service_requests/38P7L684B48030329", token=tok)
srs = json.loads(b).get("service_requests", [])
print("service requests:", [(x["id"], x.get("status")) for x in srs[:5]])
sid = srs[0]["id"] if srs else 6
print("PUT status ->", req(f"/workshop/api/mechanic/service_request/{sid}", "PUT", {"status": "completed"}, tok))
