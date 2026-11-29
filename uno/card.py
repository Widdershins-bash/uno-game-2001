class Card:
    def __init__(self, color, value):
        self.color = color
        self.value = value

    def can_play_on(self, other_card):
        return (
            self.color == other_card.color
            or self.value == other_card.value
            or self.color == "Wild"
        )

    def __str__(self):
        if self.color == "Wild":
            return self.value
        return f"{self.color} {self.value}"
