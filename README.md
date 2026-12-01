# SPIN CYCLE — Pitch a Game in One Line

Entry for the make.fun competition
[u-shino-pitch-a-game-in-one-line-a0014c57](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
("Pitch a Game in One Line").

## The pitch

> SPIN CYCLE: a retired supervillain runs a laundromat for heroes — every cape you wash leaks a secret, and one stain could expose yours.

135 characters, one line. The game: a retired supervillain runs a laundromat
for superheroes. Every cape that comes through the wash leaks its owner's
secret — and one stain could expose the laundromat owner's own past.

## How to run

```sh
python3 main.py
```

`main.py` (pure Python standard library, no dependencies) writes the pitch
line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
sets its mode to `0644`, and prints the line. The output is fully
deterministic: the same line is written on every run.
