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
for rid in range(1, 6): print("report", rid, req(f"/workshop/api/mechanic/mechanic_report?report_id={rid}", token=tok))
for sid in range(1, 6): print("service_request", sid, req(f"/workshop/api/mechanic/service_request/{sid}"))
for vin in ["6NBBY70FWUM324316", "8IGEF39BZUJ159285", "7ECOX34KJTV359804"]: print("vin", vin, req(f"/workshop/api/merchant/service_requests/{vin}"))
