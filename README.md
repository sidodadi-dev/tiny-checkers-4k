[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sidodadi-dev/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sidodadi-dev/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers 4K

My entry for the make.fun bounty "The strongest checkers engine in 4 KB of Python": https://make.fun/bounty/tiny-checkers-01-run-20261201

`main.py` is the whole engine — one file, at most 4,096 bytes, Python 3.13 standard library only. It plays the house gauntlet through the trial env: it reads each position, searches, and posts its move back.

## How it plays

- **Board:** the 32 dark squares, pieces as small integers, full legal move generation for English draughts — compulsory captures, multi-jumps with the same piece, crowning ends the move, kings jump all four diagonals.
- **Search:** negamax with alpha-beta pruning, iterative deepening to a fixed node budget (never a clock, so a replayed trial plays the same moves), a transposition table, history-heuristic ordering, MVV-LVA capture ordering, and a quiescence search over forced captures. The 40-ply no-capture draw is scored inside the search.
- **Evaluation:** material (man 100, king 170) plus compact positional terms — man advancement and centralisation, king centralisation.
- **Driver:** a small HTTP loop over the env's `/game` and `/move` routes, with a fallback to the first legal move if a reply ever fails. A position with a single legal move is played at once.

## Size

- `main.py`: at most 4,096 bytes as committed.
- Whole snapshot (`main.py`, `README.md`, `LICENSE`): at most 8,192 bytes.
- License: MIT.
