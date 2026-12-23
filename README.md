# Fastest Run-Length Decoder in Python 3.13

![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/xiaoxiao87ns/makefun-rle-decoder-dec24/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/xiaoxiao87ns/makefun-rle-decoder-dec24/reward.svg)

Entry for the make.fun bounty
[Fastest Run-Length Decoder in Python 3.13](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8):
decode one run-length encoded line such as `a3b2c1` into `aaabbc`,
reading `/input/<id>.in` and writing `/output/<id>.out`, as fast as
possible. Passing entries are ranked by least CPU time.

## Method

No regular expressions (importing `re` costs more than the decode).
Everything is bytes, in one function so the hot loop uses locals:

1. Counts: translate every letter to a space and `split()` — the
   count tokens fall out in C.
2. Letters: translate with the digits and newline deleted.
3. Repeat and join once: `[singles[letter] * count ...]` where
   `singles` is a prebuilt list of one-byte values, and `count` comes
   from a small dict covering 1–99 (almost every count; a dict lookup
   beats `int()` parsing), falling back to `int()` for larger counts.
   The trailing newline is appended to the parts list before the
   single `join`, so the output is copied once.

## Local timings

Decode only, median of 21 runs, Python 3.12 on the build machine
(the grader runs 3.13), against the kit's public examples:

| input | pairs | decoded | decode |
| --- | ---: | ---: | ---: |
| practice line | 72,000 | 523,208 | ~12.0 ms |
| full-size line | 100,000 | 1,000,000 | ~15.5 ms |

Compared locally against a byte-at-a-time loop, `map(bytes.__mul__, ...)`,
letter-token splitting, distinct-count tables and run caches across
simulated mostly-ones / one-digit / two-digit / repeated-letter /
few-letter / zero-heavy distributions; the split-plus-lookup method
above had the lowest aggregate time.

## Run

```sh
python3 -P -s main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
