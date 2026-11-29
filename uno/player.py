from uno.card import Card
from uno.constants import COLORS
import random


class Player:
    def __init__(self, name, is_cpu: bool = False) -> None:
        self.name: str = name
        self.hand: list[Card] = []
        self.valid_selections: list[int] = []
        self.is_cpu: bool = is_cpu

    def __repr__(self) -> str:
        return self.name

    def display_hand(self) -> None:
        card_partial: str = ""
        for i, card in enumerate(self.hand):
            card_partial += f" {i if i in self.valid_selections else 'X':>2}: | {card} |"

        hand_length: int = len(card_partial)
        print(f"{hand_length * "_"}\n\n{card_partial}\n{hand_length * "_"}")

    def _update_valid_selections(self, top_card: Card) -> None:
        self.valid_selections.clear()
        for i, card in enumerate(self.hand):
            if card.card_can_play_on(top_card):
                self.valid_selections.append(i)

    def choose_card(self, selection: int) -> Card:
        return self.hand.pop(selection)

    def choose_color(self) -> str:
        options: str = ", ".join(f"{i}: {color}" for i, color in enumerate(COLORS))
        while True:
            choice: str = input(f"Choose a color ({options}): ").strip()
            if choice.isdigit() and int(choice) < len(COLORS):
                return COLORS[int(choice)]
            for color in COLORS:
                if choice.lower() == color.lower():
                    return color
            print("| Please choose a valid color |")

    def can_play_on(self, top_card: Card) -> bool:
        self._update_valid_selections(top_card)
        return bool(self.valid_selections)

    def end_turn(self) -> None:
        self.valid_selections.clear()


class ComputerPlayer(Player):

    def __init__(self, name, is_cpu: bool = True) -> None:
        super().__init__(name, is_cpu)

    # selection will be -1 to signal a bot selection
    def choose_card(self, selection: int = -1) -> Card:
        return self.hand.pop(random.choice(self.valid_selections))

    def choose_color(self) -> str:
        # pick the color the bot holds the most of (random if it only has wilds left)
        counts: dict[str, int] = {color: 0 for color in COLORS}
        for card in self.hand:
            if not card.is_wild():
                counts[card.color] += 1
        if not any(counts.values()):
            return random.choice(COLORS)
        return max(counts, key=lambda color: counts[color])
