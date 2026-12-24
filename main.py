import os
from itertools import accumulate, islice

DIGITS = b"0123456789"


def interleave(d):
    out = bytearray(2 * len(d))
    out[0::2] = d
    out[1::2] = b"1" * len(d)
    return bytes(out)


def encode(d):
    n = len(d)
    if n == 0:
        return b""
    x = int.from_bytes(d, "little")
    diff = x ^ (x >> 8)
    ones = int.from_bytes(b"\x01" * n, "little")
    highs = ones << 7
    low7 = highs - ones
    zero = ~(((diff & low7) + low7) | diff) & highs
    mask = (highs ^ zero).to_bytes(n, "little")
    runs = mask.count(b"\x80")
    repeats = n - runs
    if repeats == 0:
        return interleave(d)
    if repeats * 4 < n:
        full = interleave(d)
        pieces = []
        prev = 0
        pos = mask.find(b"\x00")
        while pos != -1:
            end = mask.find(b"\x80", pos)
            if pos > prev:
                pieces.append(full[2 * prev:2 * pos])
            pieces.append(d[pos:pos + 1] + str(end - pos + 1).encode())
            prev = end + 1
            pos = mask.find(b"\x00", prev)
        if prev < n:
            pieces.append(full[2 * prev:])
        return b"".join(pieces)
    lengths = [len(s) + 1 for s in mask.split(b"\x80")[:-1]]
    chars = bytes(map(d.__getitem__, islice(accumulate(lengths, initial=0), runs)))
    if max(lengths) < 10:
        out = bytearray(2 * runs)
        out[0::2] = chars
        out[1::2] = bytes(map(DIGITS.__getitem__, lengths))
        return bytes(out)
    return b"".join(
        bytes((c,)) + str(length).encode() for c, length in zip(chars, lengths)
    )


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().strip()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(encode(data) + b"\n")


if __name__ == "__main__":
    main()
