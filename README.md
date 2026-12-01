[![u-shino-pitch-a-game-in-one-line-a0014c57](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/shusay12/makefun-u-shino-pitch-a-game-in-one-line-a0014c57/rank.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/shusay12/makefun-u-shino-pitch-a-game-in-one-line-a0014c57/reward.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)

# Pitch a Game in One Line

A tiny deterministic program for the make.fun bounty
"Pitch a Game in One Line"
(u-shino-pitch-a-game-in-one-line-a0014c57).
Running `main.py` (Python 3.13, standard library only, no network, no
randomness) writes exactly one line — an original one-line game pitch —
to `/output/entry.txt`. It runs identically every time.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Entry

> FOLDWARD: a postman in a paper world creases mountains flat to walk over them, then unfolds a pocketed river to flood the road behind him.

One line, 138 characters. The program asserts the entry is 1–140
characters, not only white space, and exactly one line before writing
it, then reads the file back and verifies it byte-exact.

Why this line: it names the game (FOLDWARD) and gives it an unusual
verb — folding the world itself — instead of a familiar genre. The
playable moment is concrete and visual: creasing a mountain flat to
walk over it, then unfolding a river you pocketed to flood the road
behind you. A postman, not a hero, in a paper world you can fold
gives the editor the whole game in one picture, with no filler.

## Layout

- `main.py` — the entry program
- `run1/entry.txt`, `run2/entry.txt` — two local runs, byte-identical
