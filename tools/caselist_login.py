#!/usr/bin/env python3
"""Log in to the openCaselist API with Tabroom credentials and save the session token.

Run it in your own terminal:  python3 tools/caselist_login.py
The password is read with getpass (not echoed, not stored). Only the session
token is saved, to .caselist_token (chmod 600). Delete that file to log out.
"""
import getpass, json, os, sys, urllib.request, urllib.error
from http.cookies import SimpleCookie

API = "https://api.opencaselist.com/v1"
TOKEN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".caselist_token")

user = input("Tabroom email: ").strip()
pw = getpass.getpass("Tabroom password: ")
req = urllib.request.Request(
    f"{API}/login",
    data=json.dumps({"username": user, "password": pw, "remember": True}).encode(),
    headers={"Content-Type": "application/json"},
    method="POST",
)
try:
    with urllib.request.urlopen(req) as r:
        token = None
        for h in r.headers.get_all("Set-Cookie") or []:
            c = SimpleCookie(h)
            if "caselist_token" in c:
                token = c["caselist_token"].value
        if not token:
            body = json.loads(r.read() or b"{}")
            token = body.get("token")
except urllib.error.HTTPError as e:
    sys.exit(f"Login failed: HTTP {e.code} {e.read().decode(errors='replace')}")

if not token:
    sys.exit("Login succeeded but no token came back.")
with open(TOKEN_FILE, "w") as f:
    f.write(token)
os.chmod(TOKEN_FILE, 0o600)
print(f"Saved token to {os.path.abspath(TOKEN_FILE)}")
