from uno.deck import Deck
from uno.card import Card
from uno.constants import HAND_CAPACITY, MIN_PLAYERS, MAX_PLAYERS, INTRO_WIDTH, NUMBER_VALUES
from uno.player import Player
from time import sleep
import random


class Game:
    def __init__(self, players) -> None:
        self.player_count = len(players)
        if not MIN_PLAYERS <= self.player_count <= MAX_PLAYERS:
            raise ValueError(f"Expected {MIN_PLAYERS} to {MAX_PLAYERS} players. Got {self.player_count}")

        self.players: list[Player] = players

        self.deck: Deck = Deck()
        self.deck.shuffle()
        self.pile: list[Card] = []

        self.running: bool = True
        self.active_turn: int = 0
        self.direction: int = 1  # 1 = clockwise, -1 = counter-clockwise (flipped by Reverse)

    def _deal(self, players: list[Player], how_many_cards: int = HAND_CAPACITY) -> None:
        for player in players:
            for _ in range(how_many_cards):
                new_card: Card | None = self.deck.draw()
                if new_card is None:
                    self._reset_deck()
                    new_card = self.deck.draw()
                if new_card is None:
                    # every card is in someone's hand; nothing left to draw
                    print("| No cards left to draw |")
                    return
                player.hand.append(new_card)

    def _play_card(self, card: Card) -> None:
        self.pile.append(card)

    def _reset_deck(self) -> None:
        print(f"\n{INTRO_WIDTH * "="}\n{"deck is empty...re-shuffling":^{INTRO_WIDTH}}\n{INTRO_WIDTH * "="}\n\n")
        sleep(2)

        top_card: Card = self.pile.pop()
        for card in self.pile:
            card.chosen_color = None  # wilds go back in the deck as plain wilds
        self.deck.cards = self.pile.copy()
        self.deck.shuffle()
        self.pile = [top_card]

    def _display_top_card(self) -> None:
        print(f"TOP CARD: | {self.pile[-1]} |")

    def _player_after(self, index: int) -> int:
        return (index + self.direction) % self.player_count

    def _next_turn(self, skip_next: bool = False) -> None:
        self.active_turn = self._player_after(self.active_turn)
        if skip_next:
            self.active_turn = self._player_after(self.active_turn)

    def _apply_card_effect(self, card: Card, player: Player) -> bool:
        # Handle a just-played card's special effect. Returns True if the next player loses their turn.
        next_player: Player = self.players[self._player_after(self.active_turn)]

        if card.is_wild():
            card.chosen_color = player.choose_color()
            print(f"{player.name} chose {card.chosen_color}")

        match card.value:
            case "Skip":
                print(f"| {next_player.name} is skipped! |")
                sleep(1)
                return True
            case "Reverse":
                self.direction *= -1
                if self.player_count == 2:
                    # with two players, Reverse acts like a Skip
                    print(f"| Reverse! {next_player.name} is skipped! |")
                    sleep(1)
                    return True
                print("| Reverse! Play direction switched |")
                sleep(1)
            case "Draw Two":
                print(f"| {next_player.name} draws 2 and is skipped! |")
                sleep(1)
                self._deal(players=[next_player], how_many_cards=2)
                return True
            case "Wild Draw Four":
                print(f"| {next_player.name} draws 4 and is skipped! |")
                sleep(1)
                self._deal(players=[next_player], how_many_cards=4)
                return True
        return False

    def _get_human_selection(self, player: Player) -> Card:
        player.display_hand()
        while True:
            try:
                selection: int = int(input(f"\nSelect a card from your hand using 0-{len(player.hand) - 1}: "))
            except ValueError:
                print("| Please enter an integer value |")
                continue

            if selection not in player.valid_selections:
                print("| Make sure you select a playable card |")
                continue

            return player.choose_card(selection)

    def _game_intro(self) -> str:
        display: str = f"\n{INTRO_WIDTH * "_"}\n\n{"Welcome to Buno™":^{INTRO_WIDTH}}\n{INTRO_WIDTH * "_"}\n"
        return display

    def _game_won(self, winner: Player) -> str:
        display: str = f"\n{INTRO_WIDTH * "_"}\n\n{f"{winner} won!!":^{INTRO_WIDTH}}\n{INTRO_WIDTH * "_"}\n\n\n\n"
        return display

    def _check_winner(self) -> Player | None:
        for player in self.players:
            if len(player.hand) == 0:
                return player
        return None

    def _flip_first_card(self) -> None:
        # the starting card must be a number card; put anything else back and try again
        first_flip: Card | None = self.deck.draw()
        assert first_flip is not None
        while first_flip.value not in NUMBER_VALUES:
            self.deck.cards.insert(random.randrange(len(self.deck.cards) + 1), first_flip)
            first_flip = self.deck.draw()
            assert first_flip is not None
        self.pile.append(first_flip)

    def play(self) -> None:
        print(self._game_intro())
        sleep(2)

        # get first card to start the game
        self._flip_first_card()

        # deal out cards
        self._deal(players=self.players)
        print(f"\n{INTRO_WIDTH * "_"}\n\n{"dealing cards...":^{INTRO_WIDTH}}\n{INTRO_WIDTH * "_"}\n\n")
        sleep(2)

        while self.running:

            # initialize turn
            current_player: Player = self.players[self.active_turn]
            print(f"\n\nCurrent turn: {current_player}\n")
            top_card: Card = self.pile[-1]

            # show hand and game state
            self._display_top_card()

            skip_next: bool = False
            if current_player.can_play_on(top_card):
                if not current_player.is_cpu:
                    played_card: Card = self._get_human_selection(current_player)
                else:
                    played_card = current_player.choose_card(-1)
                    print(f"{current_player.name} plays: | {played_card} |\n")
                    sleep(1)

                self._play_card(played_card)

                # check winner before applying effects (the game is over either way)
                potential_winner: Player | None = self._check_winner()
                if potential_winner:
                    print(self._game_won(potential_winner))
                    sleep(3)
                    self.running = False
                    break

                skip_next = self._apply_card_effect(played_card, current_player)

            else:
                # skip the players turn if they cannot play
                print(f"| {current_player.name} has no valid cards to play...drawing card |")
                sleep(1)
                self._deal(players=[current_player], how_many_cards=1)

            # change the turn
            current_player.end_turn()
            self._next_turn(skip_next)
