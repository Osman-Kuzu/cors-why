#!/usr/bin/env python3
"""Say why a browser would allow or block one Origin against saved response headers."""
import sys
from pathlib import Path


def headers(text):
    out = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        name, value = line.split(":", 1)
        out[name.strip().lower()] = value.strip()
    return out


def main(argv):
    if len(argv) != 3:
        print("usage: python cors-why.py <origin> <headers.txt>", file=sys.stderr)
        return 2
    origin = argv[1].strip()
    h = headers(Path(argv[2]).read_text(encoding="utf-8"))
    allow = h.get("access-control-allow-origin")
    creds = h.get("access-control-allow-credentials", "").lower() == "true"
    if allow is None:
        print("block: no Access-Control-Allow-Origin")
        return 1
    if allow == "*" and creds:
        print("block: wildcard with Access-Control-Allow-Credentials: true")
        return 1
    if allow == "*":
        print("allow: wildcard, credentials not requested")
        return 0
    if allow == origin:
        print(f"allow: Access-Control-Allow-Origin matches {origin}")
        return 0
    print(f"block: Access-Control-Allow-Origin is {allow}, not {origin}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
