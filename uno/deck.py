import random
from uno.card import Card
from uno.constants import DRAW_FOUR_AND_WILDS


class Deck:
    def __init__(self):
        self.cards: list[Card] = []
        self._build()

    def _build(self):
        colors = ["Red", "Yellow", "Green", "Blue"]
        values = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "Skip", "Reverse", "Draw Two"]

        for color in colors:
            # One 0 card per color (4 total)
            self.cards.append(Card(color, "0"))
            # Two of each 1-9 and action card per color (96 total)
            for value in values[1:]:
                self.cards.append(Card(color, value))
                self.cards.append(Card(color, value))

        # Four Wild and four Wild Draw Four cards (8 total -> 108 total)
        for _ in range(DRAW_FOUR_AND_WILDS):
            self.cards.append(Card("Wild", "Wild"))
            self.cards.append(Card("Wild", "Wild Draw Four"))

    def shuffle(self):
        random.shuffle(self.cards)

    def draw(self) -> Card | None:
        if self.cards:
            return self.cards.pop()
        return None
