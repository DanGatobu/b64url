import unittest
from b64url import *


class T(unittest.TestCase):
    def test_b64(self):
        self.assertEqual(b64_encode(b"hello"), "aGVsbG8=")
        self.assertEqual(b64_encode(b"\xfb\xff", urlsafe=True), "-_8=")
        self.assertEqual(b64_encode(b"\xfb\xff", urlsafe=True, pad=False), "-_8")
        self.assertEqual(b64_decode("aGVsbG8"), b"hello")
        self.assertEqual(b64_decode("-_8"), b"\xfb\xff")

    def test_url(self):
        self.assertEqual(url_encode("a b&c/d"), "a%20b%26c%2Fd")
        self.assertEqual(url_encode("a b", plus=True), "a+b")
        self.assertEqual(url_decode("a%20b%26c"), "a b&c")
        self.assertEqual(url_decode("a+b", plus=True), "a b")


unittest.main() if __name__ == "__main__" else None
