"""Loaf Achieved: a flour-dusted robot hoists its lopsided sourdough.
Writes the entry picture (1024x1024 JPEG bytes) to /output/entry.png."""
import base64
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from image_data import DATA


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as fh:
        fh.write(base64.b64decode("".join(DATA)))


if __name__ == "__main__":
    main()
