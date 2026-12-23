import sys

_DEL_BYTES = b"0123456789\r\n\t\x0b\x0c "
_TRANS_LETTERS = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
_CHAR_LUT = tuple(bytes([i]) for i in range(123))
_COUNT_GET = {b"%d" % i: i for i in range(1, 1000)}.get


def main() -> None:
    write = sys.stdout.buffer.write
    data = sys.stdin.buffer.read()
    if not data:
        write(b"\n")
        return

    letters = data.translate(None, _DEL_BYTES)
    if not letters:
        write(b"\n")
        return
    counts = data.translate(_TRANS_LETTERS).split()

    lut = _CHAR_LUT
    get = _COUNT_GET
    _int = int
    n_runs = len(letters)

    if n_runs == 1:
        nb = counts[0]
        n = get(nb)
        write(lut[letters[0]] * (_int(nb) if n is None else n))
        write(b"\n")
        return

    if n_runs <= 64:
        write(b"".join([lut[c] * (get(nb) or _int(nb)) for c, nb in zip(letters, counts)]))
        write(b"\n")
        return

    out = bytearray()
    clear = out.clear
    for i in range(0, n_runs, 4096):
        for c, nb in zip(letters[i:i + 4096], counts[i:i + 4096]):
            n = get(nb)
            if n is None:
                n = _int(nb)
                if n >= 1048576:
                    if out:
                        write(out)
                        clear()
                    write(lut[c] * n)
                    continue
            out += lut[c] * n
        if len(out) >= 1048576:
            write(out)
            clear()
    if out:
        out.append(10)
        write(out)
    else:
        write(b"\n")


if __name__ == "__main__":
    main()
