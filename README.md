# Your Job in 2027: The Sharpest Line

Entry for the make.fun bounty
[u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
($2, winner takes all, fee $0).

## What it does

`main.py` (Python stdlib only) writes exactly one sentence — a prediction
about what AI does to one specific job in 2027 — to `/output/entry.txt`.

The line (135 characters):

> In 2027 the robot tattooist will ink a perfect line every time and never understand why you wanted your ex's name covered, not removed.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Self-checks

The program asserts before writing: UTF-8, non-whitespace, exactly one
sentence, 1–140 characters, single line. Output is byte-identical across runs.

## License

MIT — see `LICENSE`.
