# Card Game

A small command-line card game written in Python. A few friends (or imaginary ones) sit down, a deck gets shuffled, and over ten rounds we see who ends up on top.

## How it works

- A standard 52-card deck with 4 suits and 13 ranks.
- You choose how many players take part (2 to 10).
- Every round the deck is shuffled once per player, then each player is dealt one card.
- The highest rank wins the round. If two players have the same rank, the suit breaks the tie: Clubs < Diamonds < Hearts < Spades.
- After 10 rounds, the game prints how many rounds each player won.

## Running it

You only need Python 3.7 or newer. No extra packages.

```
python cardgame.py
```

Example output:

```
Number of players (2-10): 3
Round 1: P1: 3 of Diamonds, P2: 5 of Clubs, P3: 7 of Hearts -> Player 3 wins
...

--- End of the day ---
Player 1 won 3 round(s)
Player 2 won 5 round(s)
Player 3 won 2 round(s)
```

## Tests

```
python -m unittest
```

## Tweaking

The number of rounds is the `ROUNDS` constant at the top of `cardgame.py`.
