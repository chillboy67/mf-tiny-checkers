# mf-tiny-checkers

The strongest checkers engine in 4 KB of Python, built for the make.fun tiny-checkers bounty.

[Competition](https://make.fun/c/tiny-checkers-01-run-20261201)

[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/chillboy67/mf-tiny-checkers/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/chillboy67/mf-tiny-checkers/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

## Engine

Bitboard move generation with compulsory multi-jump captures and crowning, negamax alpha-beta with a transposition table and capture-only quiescence, iterative deepening to a fixed 20,000-node budget per move. Material plus piece-square evaluation, king value 250. The driver talks to the make.fun env at `MAKEFUN_ENV_URL`, plays one game after another, and resigns only when it has no legal move. Deterministic: no clock, no randomness, no model calls — the same position always plays the same move.
