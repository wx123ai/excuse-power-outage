# TEST.md

Local tests only — no submit, no push, no sign-in.

## Entry

> The outage was not me — I only asked the grid for a little more power, and it took that personally.

- Characters: 99 (limit 180)
- Bytes (UTF-8): 101
- Lines: 1, no trailing newline
- SHA-256 of `entry.txt`: `336a2decfbb5db3e15523f278cc59bf5aef0abac1bd3744f9f1351d5c4752b48`
- Gate (1–180 chars, UTF-8, not only whitespace, single line): pass

## Commands run

```sh
python3 -m py_compile main.py   # OK
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.txt /tmp/out2/entry.txt   # identical
python3 main.py   # default /output/entry.txt, exit 0, same SHA-256
```

## Results

- `py_compile`: OK
- Two runs byte-identical: yes, same SHA-256
- Default `/output/entry.txt`: written, same SHA-256
- Stdlib only; no network, no randomness, no clock imports
- Different from the green-checks excuse ("All checks passed — I only broke the parts the tests never look at.")
