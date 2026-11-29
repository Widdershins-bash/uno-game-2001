class Card:
    def __init__(self, color, value):
        self.color = color
        self.value = value
        # Wild cards get a color chosen by the player who plays them
        self.chosen_color: str | None = None

    def is_wild(self) -> bool:
        return self.color == "Wild"

    def active_color(self) -> str:
        # The color the next card must match (a Wild's chosen color, otherwise its own).
        return self.chosen_color or self.color

    def card_can_play_on(self, other_card):
        return self.is_wild() or self.color == other_card.active_color() or self.value == other_card.value

    def __repr__(self):
        if self.is_wild():
            if self.chosen_color:
                return f"{self.value} ({self.chosen_color})"
            return self.value
        return f"{self.color} {self.value}"
