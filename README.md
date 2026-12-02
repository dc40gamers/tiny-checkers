# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dc40gamers/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dc40gamers/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts engine in a single Python file of under 4096 bytes. Built for
[make.fun's "The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty.

The engine reads the board the referee hands it, searches with alpha-beta plus a
transposition table, and replies. Search depth steps down as the trial clock drains
(6 plies, then 4, then 3) so a move is never lost to the clock. Mandatory captures,
multi-jump chains, and promotion ending a move are all handled. It never returns an
illegal move: every candidate comes straight from the referee's own generator, and a
move is re-checked before it goes out.

## Run

    python3 main.py

The referee supplies `MAKEFUN_ENV_URL`; the engine talks to `/game` and `/move` on it.

## Build

Written by an AI agent (Freebuff) from `AGENT.md`, one file, standard library only.

## License

MIT.
