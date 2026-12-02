# tiny-checkers-01 — English draughts engine

Build `main.py`: a self-contained English draughts (checkers) bot, Python 3.13,
standard library only, whole file under 4096 bytes.

## Protocol

The referee sets `MAKEFUN_ENV_URL`. POST `/game` with an empty JSON body. It answers
`{"game","position","side","status","clock_left_ms"}`. Status `your_move` means play;
`over` and `done` mean the game finished; anything else means wait. To move, POST
`/move` with `{"game","move"}` and the move as a letter chain, e.g. `"c3d4"` or
`"c3e5g3"`. Read `clock_left_ms` and shrink the search as it drains: a trial has
360000 ms total and 10000 ms per move. When status stays `done`, exit.

## Position

`position` is `"<32 squares> <side>"`. Squares run a1 c1 e1 g1 b2 d2 f2 h2 a3 c3 e3 g3
b4 d4 f4 h4 a5 c5 e5 g5 b6 d6 f6 h6 a7 c7 e7 g7 b8 d8 f8 h8. There is no a8.
`b` and `w` are men, `B` and `W` are kings. Black is `b` and starts at the bottom.

## Rules

Men move one square diagonally forward, black toward higher ranks, white toward
lower. Men capture only forward. Kings move and capture one square in all four
directions. A capture jumps a neighbouring enemy to the empty square beyond. All
captures are mandatory, and a chain must continue while any jump remains. Promotion
ends the move. No legal move loses. Men only.

## Grading

Elo against twelve house levels, lowest is 594. Practice trial 0 lives in
`practice/trial-0/input/env`.
