import unittest

from uno.card import Card
from uno.game import Game
from uno.player import ComputerPlayer, Player


class TestGame(unittest.TestCase):

    def setUp(self) -> None:
        self.players = [ComputerPlayer("A"), ComputerPlayer("B")]
        self.game = Game(self.players)
        self.game.pile.append(Card("Red", "5"))

    def test_init(self):
        players = [Player("You"), ComputerPlayer("CPU")]
        self.assertEqual(Game(players).players, players)

    def test_invalid_player_count(self):
        with self.assertRaises(ValueError):
            Game([Player("Solo")])

    def test_computer_player_is_cpu(self):
        self.assertTrue(ComputerPlayer("CPU").is_cpu)

    def test_skip(self):
        self.assertTrue(self.game._apply_card_effect(Card("Red", "Skip"), self.players[0]))
        self.game._next_turn(skip_next=True)
        self.assertEqual(self.game.active_turn, 0)

    def test_reverse_two_players_acts_as_skip(self):
        self.assertTrue(self.game._apply_card_effect(Card("Red", "Reverse"), self.players[0]))
        self.assertEqual(self.game.direction, -1)

    def test_draw_two(self):
        skip = self.game._apply_card_effect(Card("Red", "Draw Two"), self.players[0])
        self.assertTrue(skip)
        self.assertEqual(len(self.players[1].hand), 2)

    def test_wild_draw_four(self):
        card = Card("Wild", "Wild Draw Four")
        self.players[0].hand = [Card("Blue", "1"), Card("Blue", "2")]
        skip = self.game._apply_card_effect(card, self.players[0])
        self.assertTrue(skip)
        self.assertEqual(card.chosen_color, "Blue")
        self.assertEqual(len(self.players[1].hand), 4)

    def test_wild_sets_color_without_skip(self):
        card = Card("Wild", "Wild")
        self.assertFalse(self.game._apply_card_effect(card, self.players[0]))
        self.assertIsNotNone(card.chosen_color)

    def test_reset_deck_keeps_top_and_clears_wild_colors(self):
        wild = Card("Wild", "Wild")
        wild.chosen_color = "Red"
        top = Card("Blue", "3")
        self.game.pile = [wild, top]
        self.game.deck.cards = []
        self.game._deal([self.players[0]], 1)
        self.assertEqual(self.game.pile, [top])
        self.assertEqual(len(self.players[0].hand), 1)
        self.assertIsNone(wild.chosen_color)


if __name__ == "__main__":
    unittest.main()
