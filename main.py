"""Fastest run-length decoder.

Reads the single /input/<id>.in file and writes /output/<id>.out.
Method: split the counts out by turning letters into spaces, take the
letters by deleting digits, then repeat each letter its count of times
and join once. No regular expressions.
"""

import os


def main():
    # Everything in a function: local variable lookups in the hot
    # list comprehension are faster than module globals.
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    counts = data.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split()
    letters = data.translate(None, b"0123456789\n")
    singles = [bytes([i]) for i in range(256)]
    # Almost every count is 1-99; a dict lookup beats int() parsing there.
    # Larger counts (a few per test) fall back to int().
    small = {b"%d" % i: i for i in range(1, 100)}
    get = small.get
    parts = [singles[letter] * (get(count) or int(count)) for letter, count in zip(letters, counts)]
    parts.append(b"\n")

    with open("/output/" + name[:-2] + "out", "wb") as f:
        f.write(b"".join(parts))


main()
