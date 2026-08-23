"""Game hub: pick a game to play.

Run it with: python3 play.py
"""

import play_budget_survival
import play_compound_guess

GAMES = {
    "1": ("Compound Interest Guesser", play_compound_guess.play),
    "2": ("Budget Survival", play_budget_survival.play),
}


def main():
    print("=== Finance Game Hub ===")
    for key, (name, _) in GAMES.items():
        print(f"  {key}) {name}")
    choice = input("> ").strip()
    _, func = GAMES.get(choice, GAMES["1"])
    print()
    func()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nThanks for playing!")
