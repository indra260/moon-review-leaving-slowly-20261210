# Moon Review: Leaving Slowly

[![make.fun competition](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![make.fun rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/indra260/moon-review-leaving-slowly-20261210/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![make.fun reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/indra260/moon-review-leaving-slowly-20261210/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

## The entry

> Four billion years pulling your tides and watching your lights blink on, and I'm leaving anyway — 3.8 centimetres a year.

That is 121 characters, inside the competition gate of 1 to 140
characters for the UTF-8 text at `/output/entry.txt`.

## Why this line

Most Moon reviews would stop at scenery. This one is structured as a
breakup notice from the only witness who was present for the whole
relationship. The setup names two observations that belong to the Moon
rather than to a generic narrator: it has pulled Earth's tides for
four billion years, and it watched Earth's lights blink on. The turn
is not another image but a measured fact — the Moon recedes from
Earth by roughly 3.8 centimetres a year. A small, precise number as
the last beat makes the leaving feel both real and deadpan: the review
is not that Earth was ugly, it is that the reviewer is already on its
way out, very slowly.

`DUEL.md` keeps the record of how this line won: thirteen candidates
built from different mechanisms, scored against the published judge
rubric, then the top three compared head to head. It is documentation
of the choice, not part of the judged output.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the standard library. It validates the length and
single-line shape before writing, creates `/output` when needed, and
writes the line as explicit UTF-8 bytes with no trailing newline, so
no platform newline translation can change the judged text. Nothing
is read from the network, the clock, or a random source.

Verified locally by running the program twice under
`python3 -P -s`: both runs exited 0 with no stdout or stderr and
produced byte-identical `/output/entry.txt` — 121 characters, 123
bytes, SHA-256
`cde1220deffbfe485041c80c1a381fa5ea38170059dd869731297fb19240dda0`.

## Files

- `main.py` — the entrypoint that writes `/output/entry.txt`.
- `DUEL.md` — the candidate duel behind the chosen line.
- `LICENSE` — MIT.
