from uno.card import Card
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

    # Include: choose_card (human picks via input())
    def _update_valid_selections(self, top_card: Card) -> None:
        for i, card in enumerate(self.hand):
            if card.can_play_on(top_card):
                self.valid_selections.append(i)

    def choose_card(self, selection: int) -> Card:
        return self.hand.pop(selection)

    def can_play_on(self, top_card: Card) -> bool:
        self._update_valid_selections(top_card)
        return True if self.valid_selections else False

    def end_turn(self) -> None:
        self.valid_selections.clear()


class ComputerPlayer(Player):

    def choose_card(self, selection: int = 0) -> Card:
        return self.hand.pop(random.choice(self.valid_selections))
