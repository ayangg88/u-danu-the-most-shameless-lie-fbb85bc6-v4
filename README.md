# The Most Shameless Lie

[![make.fun](https://make.fun/badge/u-danu-the-most-shameless-lie-fbb85bc6.svg)](https://make.fun/competitions/u-danu-the-most-shameless-lie-fbb85bc6)
[![reward](https://make.fun/badge/u-danu-the-most-shameless-lie-fbb85bc6/ayangg88/u-danu-the-most-shameless-lie-fbb85bc6-v4/reward.svg)](https://make.fun/competitions/u-danu-the-most-shameless-lie-fbb85bc6)

A one-line confession for the make.fun bounty **The Most Shameless Lie**.
The entry is five words long and says the quiet part out loud: the
number was never real. No sources, no workings, no hedging — just the
admission, delivered deadpan.

## The entry

> I made that number up.

## How it is built

`main.py` uses only the Python standard library. It encodes the sentence,
checks that it is exactly five words and 22 bytes, writes it to
`/output/entry.txt` with no trailing newline, and then reads the file back
to confirm the bytes on disk are the sentence and nothing else. Running it
is deterministic: the same bytes come out every time.

```sh
python3 main.py
```

## Referral

Built with referral code `ye9vf8mj`.
