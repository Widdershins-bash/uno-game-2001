from uno.game import Game
from uno.player import ComputerPlayer, Player


def main():
    game = Game([Player("You"), ComputerPlayer("CPU", is_cpu=True)])
    game.play()


if __name__ == "__main__":
    main()
