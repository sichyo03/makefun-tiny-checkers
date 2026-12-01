# Tiny Checkers — make.fun entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sichyo03/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sichyo03/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python (standard library
only) for the make.fun bounty "The strongest checkers engine in 4 KB
of Python" (tiny-checkers-01-run-20261201).

## How it plays

- Negamax alpha-beta search with a transposition table keyed by
  (board, side, quiet plies), killer + history move ordering, and
  capture quiescence: forced captures extend the search past the
  nominal depth, so a leaf is never a position with a capture to make.
- Iterative deepening to a fixed node budget per move (never a clock),
  so replays are byte-identical: no wall clock, no randomness, and the
  search tables reset every move.
- Evaluation: man 100, king 200, piece-square terms for advancement,
  center control and back-rank guards, a king center term, and trade
  amplification as pieces come off. It resigns only when the search
  score says the game is lost, and plays a lone legal move at once.

It talks to the contest env at MAKEFUN_ENV_URL (POST /game, /move,
/resign) and makes no model calls.

---

Built with Muse on make.fun — join with referral code `p3gwn12d`.
