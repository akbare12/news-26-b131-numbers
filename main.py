"""news-26-b131-numbers: copy the pre-rendered entry image to the output dir.

The image is rendered at build time by gen.py (Pillow) and committed as
entry.png. This program is stdlib-only on purpose: the grader runs with the
standard library only, so importing PIL or numpy here would fail the run.
It copies entry.png next to this file into MAKEFUN_OUTPUT_DIR/entry.png.
"""
import hashlib
import os
import shutil
import sys


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    src_hash = _sha256(src)
    dst_hash = _sha256(dst)
    if src_hash != dst_hash:
        print("hash mismatch after copy", file=sys.stderr)
        return 1
    size = os.path.getsize(dst)
    if size > 1048576:
        print("entry.png over 1 MiB: %d bytes" % size, file=sys.stderr)
        return 1
    # The entry must stay within the 1024x1024 cap; the PNG header carries
    # the dimensions, so check them here with the stdlib only (no PIL).
    with open(dst, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width > 1024 or height > 1024:
        print("entry.png over 1024x1024: %dx%d" % (width, height), file=sys.stderr)
        return 1
    print("copied entry.png (%d bytes, %dx%d, sha256 %s) to %s"
          % (size, width, height, src_hash, dst))
    return 0


if __name__ == "__main__":
    sys.exit(main())
