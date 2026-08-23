"""Compound Interest Guesser: a small terminal game built on src/investment.py.

Run it with: python3 play_compound_guess.py
"""

import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from investment import future_value

from leaderboard import print_leaderboard, record_score

DIFFICULTIES = {
    "1": ("Easy", (500, 5000), (0.02, 0.08), (1, 10)),
    "2": ("Medium", (1000, 50000), (0.02, 0.15), (1, 20)),
    "3": ("Hard", (1000, 250000), (0.01, 0.20), (1, 40)),
}

RANKS = [
    (90, "Wall Street Wizard"),
    (70, "Solid Saver"),
    (50, "Cautious Investor"),
    (30, "Rookie Numbers-Guy"),
    (0, "Needs a Financial Advisor"),
]


def choose_difficulty():
    print("Choose a difficulty:")
    for key, (name, *_ ) in DIFFICULTIES.items():
        print(f"  {key}) {name}")
    choice = input("> ").strip()
    return DIFFICULTIES.get(choice, DIFFICULTIES["1"])


def read_guess():
    while True:
        raw = input("Your guess for the future value ($): ").strip().replace(",", "").replace("$", "")
        try:
            return float(raw)
        except ValueError:
            print("That's not a number, try again.")


def score_round(guess, actual):
    error_pct = abs(guess - actual) / actual
    points = max(0, round(100 - error_pct * 100))
    return points, error_pct


def rank_for(average_score):
    for threshold, name in RANKS:
        if average_score >= threshold:
            return name
    return RANKS[-1][1]


def play():
    print("=== Compound Interest Guesser ===")
    print("You'll be given a principal, an annual rate, and a number of years.")
    print("Guess the future value as closely as you can. Closer guesses score higher.\n")

    name, principal_range, rate_range, years_range = choose_difficulty()
    rounds = 5
    print(f"\nDifficulty: {name} | {rounds} rounds\n")

    total_score = 0
    streak = 0
    best_streak = 0

    for round_num in range(1, rounds + 1):
        principal = round(random.uniform(*principal_range), 2)
        rate = round(random.uniform(*rate_range), 4)
        years = random.randint(*years_range)

        print(f"--- Round {round_num}/{rounds} ---")
        print(f"Principal: ${principal:,.2f}")
        print(f"Annual rate: {rate * 100:.2f}%")
        print(f"Years: {years}")

        guess = read_guess()
        actual = future_value(principal, rate, years)
        points, error_pct = score_round(guess, actual)
        total_score += points

        if error_pct < 0.10:
            streak += 1
            best_streak = max(best_streak, streak)
        else:
            streak = 0

        print(f"Actual future value: ${actual:,.2f}")
        print(f"Off by {error_pct * 100:.1f}% -> {points} points" + (f" (streak x{streak}!)" if streak > 1 else ""))
        print()

    average_score = total_score / rounds
    print("=== Game Over ===")
    print(f"Total score: {total_score}/{rounds * 100}")
    print(f"Average: {average_score:.1f}/100")
    print(f"Best streak: {best_streak}")
    print(f"Rank: {rank_for(average_score)}")

    player = input("\nEnter your name for the leaderboard (blank to skip): ").strip()
    if player:
        record_score("compound_guess", player, total_score)
    print()
    print_leaderboard("compound_guess")


if __name__ == "__main__":
    try:
        play()
    except (KeyboardInterrupt, EOFError):
        print("\nThanks for playing!")
