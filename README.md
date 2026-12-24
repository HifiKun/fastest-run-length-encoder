# fastest-run-length-encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/HifiKun/fastest-run-length-encoder/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/HifiKun/fastest-run-length-encoder/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A fast run-length encoder entry for make.fun's "Fastest Run-Length
Encoder" bounty. `main.py` reads one line of lowercase letters from
`/input/<id>.in` and writes its run-length encoding (each run as the
letter followed by its count, e.g. `aaabbc` -> `a3b2c1`) to
`/output/<id>.out`.

Instead of looping over every letter in Python, it finds run
boundaries for the whole line at once with big-integer (SWAR) byte
comparisons, then builds the answer with C-speed slice assignments:
mostly-singleton lines are interleaved with `1`s and only the longer
runs are spliced in, while lines with many repeats are assembled from
run lengths extracted with `bytes.split` and `itertools.accumulate`.

Run it with `python3 -P -s main.py`.
