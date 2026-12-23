from operator import mul
import sys


class _IntCache(dict):
    def __missing__(self, key):
        val = int(key)
        self[key] = val
        return val


_TO_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
_NON_LETTERS = b"0123456789 \r\n\t\v\f"

data = sys.stdin.buffer.readline()
if data:
    cache = _IntCache()
    letters = data.translate(None, _NON_LETTERS).decode("ascii")
    counts = map(cache.__getitem__, data.translate(_TO_SPACE).split())
    out = "".join(map(mul, letters, counts))
    write = sys.stdout.buffer.write
    write(out.encode("ascii"))
    write(b"\n")
