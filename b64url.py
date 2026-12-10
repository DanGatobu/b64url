"""Base64 / base64url / percent-encoding CLI. Reads stdin or an argument."""
import argparse, base64, sys, urllib.parse


def b64_encode(data: bytes, urlsafe=False, pad=True) -> str:
    s = (base64.urlsafe_b64encode if urlsafe else base64.b64encode)(data).decode()
    return s if pad else s.rstrip("=")


def b64_decode(text: str) -> bytes:
    text = "".join(text.split())
    text += "=" * (-len(text) % 4)  # tolerate missing padding
    if "-" in text or "_" in text:
        return base64.urlsafe_b64decode(text)
    return base64.b64decode(text, validate=True)


def url_encode(text: str, plus=False) -> str:
    return (urllib.parse.quote_plus if plus else lambda s: urllib.parse.quote(s, safe=""))(text)


def url_decode(text: str, plus=False) -> str:
    return (urllib.parse.unquote_plus if plus else urllib.parse.unquote)(text)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["b64e", "b64d", "urle", "urld"])
    p.add_argument("text", nargs="?", help="default: read stdin")
    p.add_argument("--urlsafe", action="store_true", help="base64url alphabet")
    p.add_argument("--nopad", action="store_true", help="strip = padding")
    p.add_argument("--plus", action="store_true", help="use + for spaces (form encoding)")
    a = p.parse_args(argv)
    text = a.text if a.text is not None else sys.stdin.read().rstrip("\n")
    if a.mode == "b64e":
        print(b64_encode(text.encode(), a.urlsafe, not a.nopad))
    elif a.mode == "b64d":
        sys.stdout.write(b64_decode(text).decode("utf-8", "replace") + "\n")
    elif a.mode == "urle":
        print(url_encode(text, a.plus))
    else:
        print(url_decode(text, a.plus))


if __name__ == "__main__":
    main()
