import urllib.request, urllib.error
BASE = "http://127.0.0.1:8888"
for rid in [1, 2, 3, 4, 5]:
    url = BASE + f"/workshop/api/mechanic/download_report?filename=report_{rid}"
    try:
        with urllib.request.urlopen(url, timeout=10) as r: data = r.read(); print(rid, r.status, len(data), data[:8])
    except urllib.error.HTTPError as e: print(rid, e.code, e.read().decode()[:120])
