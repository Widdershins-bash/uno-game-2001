import unittest

from uno.card import Card


class TestCard(unittest.TestCase):
    def test_init(self):
        card = Card("red", "5")
        self.assertEqual(card.color, "red")
        self.assertEqual(card.value, "5")

    def test_match_color_or_value(self):
        self.assertTrue(Card("Red", "1").card_can_play_on(Card("Red", "9")))
        self.assertTrue(Card("Blue", "9").card_can_play_on(Card("Red", "9")))
        self.assertFalse(Card("Blue", "1").card_can_play_on(Card("Red", "9")))

    def test_wild_always_playable(self):
        self.assertTrue(Card("Wild", "Wild").card_can_play_on(Card("Red", "9")))

    def test_play_on_wild_uses_chosen_color(self):
        wild = Card("Wild", "Wild")
        wild.chosen_color = "Green"
        self.assertTrue(Card("Green", "2").card_can_play_on(wild))
        self.assertFalse(Card("Red", "2").card_can_play_on(wild))


if __name__ == "__main__":
    unittest.main()
