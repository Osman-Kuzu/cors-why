# cors-why

Given one Origin and a file of saved response headers, cors-why prints why a browser would allow or block that response.

```
python cors-why.py https://a.example headers.txt
```

```
block: wildcard with Access-Control-Allow-Credentials: true
```

Exit code is 1 on block, 0 on allow. The three cases the test covers are a bare wildcard (allow), a wildcard with credentials (block), and an allow-origin that equals the Origin (allow).

```
python test_cors-why.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): `Vary: Origin`, and preflight `Access-Control-Allow-Methods`.
