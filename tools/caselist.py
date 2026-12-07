#!/usr/bin/env python3
"""Small openCaselist API client. Uses the token in ../.caselist_token.
Usage:
  caselist.py schools <caselist>
  caselist.py teams <caselist> <school>
  caselist.py rounds <caselist> <school> <team>
  caselist.py cites <caselist> <school> <team>
  caselist.py download <path> <outfile>
"""
import json, os, sys, urllib.request, urllib.parse
API = "https://api.opencaselist.com/v1"
TOK = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".caselist_token")).read().strip()
def get(url, raw=False, tries=6):
    import time, urllib.error
    req = urllib.request.Request(url, headers={"Cookie": f"caselist_token={TOK}"})
    for i in range(tries):
        try:
            with urllib.request.urlopen(req) as r:
                b = r.read()
            return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == tries - 1: raise
            time.sleep(int(e.headers.get("Retry-After") or 15 * (i + 1)))
q = urllib.parse.quote
def main(a):
    cmd = a[0]
    if cmd == "schools": print(json.dumps(get(f"{API}/caselists/{a[1]}/schools"), indent=1))
    elif cmd == "teams": print(json.dumps(get(f"{API}/caselists/{a[1]}/schools/{q(a[2])}/teams"), indent=1))
    elif cmd in ("rounds", "cites"): print(json.dumps(get(f"{API}/caselists/{a[1]}/schools/{q(a[2])}/teams/{q(a[3])}/{cmd}"), indent=1))
    elif cmd == "download":
        b = get(f"{API}/download?path={q(a[1])}", raw=True); open(a[2], "wb").write(b); print("saved", a[2], len(b))
if __name__ == "__main__": main(sys.argv[1:])
