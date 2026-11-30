# UNO (terminal)

UNO with a terminal interface and computer opponent(s). Standard library only — no installs needed.

## Developers
- Kaden
- Nimco

## Project layout
```text
main.py           entry point
uno/
  card.py         Card class
  constants.py    Import anywhere
  deck.py         Deck (draw pile)
  player.py       Player, ComputerPlayer
  game.py         Game state + main loop
tests/
  unittest tests (test_<module>.py)
```

## Run
```bash
python main.py
```

## Test
Run from the project root:
```bash
python -m unittest -v
```

## Features
- **Full 108-Card Deck:** Generates standard UNO cards (`0–9`, `Skip`, `Reverse`, `Draw Two`, `Wild`, `Wild Draw Four`).
- **Human & CPU Gameplay:** Supports turn-based play against computer opponents.
- **Special Card Effects:** Handles `Skip`, `Reverse`, `Draw Two`, `Wild`, and `Wild Draw Four` rules.
- **Input Validation:** Uses `try/except` handling to prevent crashes on invalid user inputs.
- **Discard Reshuffling & Win Detection:** Reshuffles the discard pile when the draw deck runs out and declares a winner when a player empties their hand.

## Key OOP Concepts
- **Encapsulation:** Each class bundles its own data and methods (`Card`, `Deck`, `Player`, `Game`).
- **Composition:** `Deck` holds a list of `Card` objects, and `Game` coordinates `Deck`, `Player` objects, and the discard pile.
- **Inheritance & Polymorphism:** `ComputerPlayer` inherits from `Player` for automated turns, and `Card` overrides `__str__()` for terminal display.

