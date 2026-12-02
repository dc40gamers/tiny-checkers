# tiny-checkers-01 — English draughts engine

Build `main.py`: a self-contained draughts bot, Python 3.13 stdlib only, at most 4096 bytes total,
that talks to a local HTTP env at `$MAKEFUN_ENV_URL`.

## Protocol
- `POST /game {}` -> JSON with `status`, `position`, `colour`, `game`, `clock_left_ms`
- while `status == "your_move"`: `POST /move {"game": <id>, "move": "<a3c5>"}`; a capture chain is all squares
- `status == "done"` ends the game; then `POST /game {}` for the next one

`position` is `<32 chars> <b|w> <ply>`. Only 32 playable squares, no a8:
`a1 c1 e1 g1 b2 d2 f2 h2 a3 c3 e3 g3 b4 d4 f4 h4 a5 c5 e5 g5 b6 d6 f6 h6 a7 c7 e7 g7 b8 d8 f8 h8`
`.` empty, `b` black man, `B` black king, `w` white man, `W` white king.

Piece index = `'abcdefgh'[(n%4)*2+(n//4)%2] + str(n//4+1)`.

## Rules
Men move one diagonal forward only; kings move all four diagonals. Black moves first and forward is
toward black's promotion rank. Black promotes on rank 8, white on rank 1. A capture is mandatory and
jumps exactly one enemy piece into the empty square beyond; a capture chain continues with the same
piece while further captures exist. Promotion ends the move. A side with no move loses.
Per-trial clock 360000 ms, per-move limit 10000 ms.

## Engine
- Evaluate 100 per man, 300 per king plus a small advancement bonus
- Alpha-beta with a transposition table, depth 7
- Node budget `B` so one move stays well under 10 s
