from uno.deck import Deck
from uno.card import Card
from uno.constants import HAND_CAPACITY, MIN_PLAYERS, MAX_PLAYERS, INTRO_WIDTH
from uno.player import Player
from time import sleep


class Game:
    def __init__(self, players) -> None:
        self.player_count = len(players)
        if not MIN_PLAYERS <= self.player_count <= MAX_PLAYERS:
            assert ValueError(f"Expected {MIN_PLAYERS} to {MAX_PLAYERS}. Got {self.player_count}")

        self.players: list[Player] = players

        self.deck: Deck = Deck()
        self.deck.shuffle()
        self.pile: list[Card] = []

        self.running: bool = True
        self.active_turn: int = 0

    def _deal(self, players: list[Player], how_many_cards: int = HAND_CAPACITY) -> None:
        for player in players:
            for _ in range(how_many_cards):

                # NOTE: I expect deck.draw() to keep track of dealt cards and remaining cards in the deck
                new_card: Card | None = self.deck.draw()
                if new_card:
                    player.hand.append(new_card)
                else:
                    self._reset_deck()

    def _play_card(self, card: Card) -> None:
        self.pile.append(card)

    def _reset_deck(self) -> None:
        print(f"\n{INTRO_WIDTH * "="}\n{"deck is empty...re-shuffling":^{INTRO_WIDTH}}\n{INTRO_WIDTH * "="}\n\n")
        sleep(2)

        top_card: Card = self.pile.pop()
        self.deck.cards = self.pile.copy()
        self.deck.shuffle()
        self.pile.append(top_card)

    def _display_top_card(self) -> None:
        print(f"TOP CARD: | {self.pile[-1]} |")

    def _next_turn(self) -> None:
        self.active_turn = (self.active_turn + 1) % self.player_count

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

    def play(self) -> None:
        print(self._game_intro())
        sleep(2)

        # get first card to start the game
        first_flip: Card | None = self.deck.draw()
        assert first_flip is not None
        while first_flip.value == "Wild":
            self.deck.draw()
        self.pile.append(first_flip)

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

            if current_player.can_play_on(top_card):
                if not current_player.is_cpu:
                    current_player.display_hand()

                    # wait and validate player selection
                    valid_selection: bool = False
                    while not valid_selection:
                        try:
                            selection: int = int(
                                input(f"\nSelect a card from your hand using 0-{len(current_player.hand) - 1}: ")
                            )
                        except ValueError:
                            print(f"| Please enter an integer value |")
                            continue

                        if selection not in current_player.valid_selections:
                            print(f"| Make sure you select a playable card |")
                            continue

                        self.pile.append(current_player.choose_card(selection))
                        valid_selection = True
                else:
                    # current player is the bot
                    bots_card: Card = current_player.choose_card(-1)
                    print(f"{current_player.name} plays: | {bots_card} |\n")
                    self.pile.append(bots_card)

            else:
                # skip the players turn if they cannot play
                print(f"| You have no valid cards to play...drawing card |")
                sleep(1)
                self._deal(players=[current_player], how_many_cards=1)

            # check winner
            potential_winner: Player | None = self._check_winner()
            if potential_winner:
                print(self._game_won(potential_winner))
                sleep(3)
                self.running = False

            # change the turn
            current_player.end_turn()
            self._next_turn()


# TODO ADD FUNCTIONALITY TO: draw twos, wild draw fours, wilds, reverses, and skips.
