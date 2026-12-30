import urllib.request, urllib.parse
BASE = "http://127.0.0.1:8888"
q = urllib.parse.urlencode({"mechanic_code": "TRAC_JHN", "problem_details": "teste de criacao sem autenticacao", "vin": "38P7L684B48030329"})
req = urllib.request.Request(BASE + "/workshop/api/mechanic/receive_report?" + q, headers={"Accept": "application/json"})
with urllib.request.urlopen(req, timeout=10) as r: print(r.status, r.read().decode())
