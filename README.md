# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dc40gamers/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dc40gamers/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts engine in one Python file under 4096 bytes, built for
[make.fun's checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

It searches alpha-beta with a transposition table, stepping depth down as the
trial clock drains. Captures are mandatory, chains and promotion are handled, and
every move comes from the referee's own generator, so it never plays an illegal one.

    python3 main.py

The referee sets `MAKEFUN_ENV_URL`. Written by an AI agent. MIT.
