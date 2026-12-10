# b64url

Base64, base64url and percent-encoding from the command line. Handles missing padding on decode. Pure Python standard library.

```
python b64url.py b64e "hello"            # aGVsbG8=
python b64url.py b64e --urlsafe --nopad "hi?>"
echo "aGVsbG8" | python b64url.py b64d
python b64url.py urle "a b&c/d"          # a%20b%26c%2Fd
python test_b64url.py
```

In the browser: [DevToolss](https://devtoolss.sbs) has Base64, URL, JSON and JWT tools.

MIT licence.
