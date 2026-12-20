#!/usr/bin/env python3
"""Patch Impactor v2.7.3 to send Anisette authentication headers as HTTP
headers on GrandSlam (gsa.apple.com) login and app-token requests.

Apple's GSA endpoint currently responds HTTP 503 Service Temporarily Unavailable
when these headers are missing from the request; with them it returns the normal
plist response. The 2FA and developer-session code paths already send them.
"""
import os
import sys

ROOT = sys.argv[1]

MARK = "// ANISETTE_HEADERS_PATCH"

LOGIN = os.path.join(ROOT, "crates/plume_core/src/auth/account/login.rs")
TOKEN = os.path.join(ROOT, "crates/plume_core/src/auth/account/token.rs")

ANCHOR = "let mut gsa_headers = HeaderMap::new();"


def insert_block(var_name: str) -> str:
    return (
        "\n        " + MARK + " (Apple GSA returns HTTP 503 without these)\n"
        "        for (k, v) in " + var_name + ".base_headers.iter() {\n"
        "            if let (Ok(name), Ok(value)) = (\n"
        "                reqwest::header::HeaderName::from_bytes(k.as_bytes()),\n"
        "                HeaderValue::from_str(v),\n"
        "            ) {\n"
        "                gsa_headers.insert(name, value);\n"
        "            }\n"
        "        }"
    )


def patch(path, var_name):
    with open(path, encoding="utf-8") as f:
        s = f.read()
    if MARK in s:
        print("already patched:", path)
        return
    idx = s.find(ANCHOR)
    if idx == -1:
        raise SystemExit("anchor not found in " + path)
    if s.find(ANCHOR, idx + 1) != -1:
        raise SystemExit("anchor not unique in " + path)
    end = idx + len(ANCHOR)
    s = s[:end] + insert_block(var_name) + s[end:]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)
    print("patched:", path)


patch(LOGIN, "anisette")
patch(TOKEN, "valid_anisette")
print("OK")
