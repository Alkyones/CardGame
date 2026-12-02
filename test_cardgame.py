import unittest

from cardgame import Card, Deck, play_day, play_round


class CardGameTest(unittest.TestCase):
    def test_deck_has_52_unique_cards(self):
        deck = Deck(shuffles=3)
        self.assertEqual(len(set(deck.cards)), 52)

    def test_higher_rank_beats_higher_suit(self):
        self.assertGreater(Card("3", "Clubs").strength, Card("2", "Spades").strength)

    def test_equal_rank_decided_by_suit(self):
        self.assertGreater(Card("5", "Spades").strength, Card("5", "Hearts").strength)

    def test_round_deals_distinct_cards_and_valid_winner(self):
        winner, hands = play_round(4)
        self.assertEqual(len(set(hands)), 4)
        self.assertIn(winner, range(4))

    def test_day_wins_sum_to_rounds(self):
        self.assertEqual(sum(play_day(3, rounds=7)), 7)


if __name__ == "__main__":
    unittest.main()
