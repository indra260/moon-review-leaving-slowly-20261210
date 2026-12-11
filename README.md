# Moon Review: Terrible Guests

[![make.fun competition](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![make.fun rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/indra260/moon-review-leaving-slowly-20261210/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![make.fun reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/indra260/moon-review-leaving-slowly-20261210/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

## The entry

> Twelve visitors signed the guest book, planted six flags, nobody back since 1972. Beautiful planet. Terrible guests.

That is 116 characters, inside the competition gate of 1 to 140
characters for the UTF-8 text at `/output/entry.txt`.

## Why this line

The previous version of this entry was a breakup notice built on the
Moon's measured recession. It was accurate and quiet, and it placed
in the middle of the field. This version changes the mechanism
entirely: the Moon as a host reading its own guest book. Only twelve
people have ever stood on it, six flags were planted, and nobody has
returned since 1972 — three checkable numbers that no generic
narrator could claim. The review format does the rest. The planet
gets the compliment a review owes its subject, then the verdict
flips onto the guests, and the line ends on the sting instead of
explaining it.

`DUEL.md` records how this line beat the incumbent and eight fresh
variants under the published judge rubric. It is documentation of
the choice, not part of the judged output.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the standard library. It validates the length
and single-line shape before writing, creates `/output` when needed,
and writes the line as explicit UTF-8 bytes with no trailing
newline, so no platform newline translation can change the judged
text. Nothing is read from the network, the clock, or a random
source.

Verified locally by running the program twice under
`python3 -P -s`: both runs exited 0 and produced byte-identical
`/output/entry.txt` — 116 characters, 116 bytes, SHA-256
`3d16c02a7d1baba86285125b5b75ecb6cc9054d29b729152d7adbc1edf570a5a`.

## Files

- `main.py` — the entrypoint that writes `/output/entry.txt`.
- `DUEL.md` — the candidate duel behind the chosen line.
- `LICENSE` — MIT.
