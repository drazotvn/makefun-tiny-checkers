# Tiny Checkers — 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/drazotvn/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/drazotvn/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for the [make.fun bounty tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201): the strongest checkers engine in 4 KB of Python.

`main.py` (4,085 bytes) plays the gauntlet through the env at
`MAKEFUN_ENV_URL`: bitboard engine (4 x 32-bit boards), iterative-deepening
alpha-beta with a transposition table, killer-move ordering and capture
quiescence, fixed 50,000-node budget per move — deterministic, no clock,
no model calls, Python 3.13 stdlib only. Eval: material (man 100, king 300)
plus advancement and centre piece-square terms. Move generation follows
OpenSpiel English draughts: compulsory captures, multi-jumps with the same
piece, crowning ends the move, no flying kings.

## Run

`python3 main.py` with `MAKEFUN_ENV_URL` set; it loops `POST /game`,
then `POST /move` until the env answers `{"status": "done"}`.

## Size

- `main.py`: 4,085 bytes (cap 4,096)
- Whole repo: under 8,192 bytes, no file over 4,096
- License: MIT
