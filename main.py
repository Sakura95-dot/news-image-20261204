"""Entry program for make.fun news-image-20261204.

The entry image is stored in this repository as base64 text
(image.b64, the base64 encoding of the 1024x1024 PNG). This program
decodes it and writes the PNG to /output/entry.png.

Deterministic, no network: both runs write identical bytes
(sha256 1df78251630059c8199ba6b184f5e0b3c94d48ac6f08f40f7eb5261609ba3cbd).
The image is embedded as text so the repository holds only text
files; the decoded output is byte-for-byte the PNG the entry ships.
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "image.b64")
DST = "/output/entry.png"

with open(SRC, "r", encoding="ascii") as f:
    data = base64.b64decode(f.read())

os.makedirs(os.path.dirname(DST), exist_ok=True)
with open(DST, "wb") as f:
    f.write(data)
