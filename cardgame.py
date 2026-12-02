import random
from dataclasses import dataclass

SUITS = ["Clubs", "Diamonds", "Hearts", "Spades"]  # weakest to strongest
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
ROUNDS = 10


@dataclass(frozen=True)
class Card:
    rank: str
    suit: str

    @property
    def strength(self):
        # Rank is compared first; suit only matters when ranks are equal.
        return RANKS.index(self.rank), SUITS.index(self.suit)

    def __str__(self):
        return f"{self.rank} of {self.suit}"


class Deck:
    def __init__(self, shuffles=1):
        self.cards = [Card(r, s) for s in SUITS for r in RANKS]
        for _ in range(shuffles):
            random.shuffle(self.cards)

    def draw(self):
        return self.cards.pop()


def play_round(player_count):
    """Shuffle once per player, deal one card each, return (winner index, hands)."""
    deck = Deck(shuffles=player_count)
    hands = [deck.draw() for _ in range(player_count)]
    winner = max(range(player_count), key=lambda i: hands[i].strength)
    return winner, hands


def play_day(player_count, rounds=ROUNDS):
    wins = [0] * player_count
    for number in range(1, rounds + 1):
        winner, hands = play_round(player_count)
        wins[winner] += 1
        shown = ", ".join(f"P{i + 1}: {c}" for i, c in enumerate(hands))
        print(f"Round {number}: {shown} -> Player {winner + 1} wins")
    return wins


def main():
    while True:
        try:
            count = int(input("Number of players (2-10): "))
            if 2 <= count <= 10:
                break
        except ValueError:
            pass
        print("Please enter a number between 2 and 10.")

    wins = play_day(count)

    print("\n--- End of the game ---")
    for i, w in enumerate(wins):
        print(f"Player {i + 1} won {w} round(s)")


if __name__ == "__main__":
    main()
