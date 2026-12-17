import json
import urllib.error
import urllib.request


def request(url, headers, method="GET", data=None, allow_404=True):
    req_headers = dict(headers)
    body = None
    if data is not None:
        req_headers["Content-Type"] = "application/json"
        body = json.dumps(data).encode()

    req = urllib.request.Request(url, data=body, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        if allow_404 and e.code == 404:
            with e:
                return e.code, e.read().decode(errors="replace")
        raise
