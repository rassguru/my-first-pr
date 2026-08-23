"""Budget Survival: a small terminal game built on src/budget.py.

Run it with: python3 play_budget_survival.py
"""

import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from budget import is_over_budget, remaining_budget, total_expenses

from leaderboard import print_leaderboard, record_score

MONTHS = 12

EXPENSE_CATEGORIES = [
    ("Rent", (900, 1600)),
    ("Groceries", (250, 500)),
    ("Utilities", (100, 250)),
    ("Transportation", (80, 300)),
]

SURPRISE_EXPENSES = [
    ("Car repair", (300, 1500)),
    ("Medical bill", (200, 2000)),
    ("Home repair", (250, 1800)),
]

DIFFICULTIES = {
    "1": ("Easy", 4500),
    "2": ("Medium", 3200),
    "3": ("Hard", 2600),
}


def choose_difficulty():
    print("Choose a difficulty (sets your monthly income):")
    for key, (name, income) in DIFFICULTIES.items():
        print(f"  {key}) {name} - ${income:,}/month")
    choice = input("> ").strip()
    return DIFFICULTIES.get(choice, DIFFICULTIES["1"])


def generate_expenses():
    labels = [name for name, _ in EXPENSE_CATEGORIES]
    expenses = [round(random.uniform(*rng), 2) for _, rng in EXPENSE_CATEGORIES]
    if random.random() < 0.35:
        name, rng = random.choice(SURPRISE_EXPENSES)
        labels.append(f"Surprise: {name}")
        expenses.append(round(random.uniform(*rng), 2))
    return labels, expenses


def read_yes_no(prompt):
    while True:
        raw = input(prompt).strip().lower()
        if raw in ("y", "yes"):
            return True
        if raw in ("n", "no"):
            return False
        print("Please answer y or n.")


def play():
    print("=== Budget Survival ===")
    print("Survive 12 months of expenses without going broke.\n")

    name, income = choose_difficulty()
    print(f"\nDifficulty: {name} | Monthly income: ${income:,}\n")

    balance = income
    guess_points = 0
    correct_guesses = 0
    months_survived = 0
    rounds_played = 0

    for month in range(1, MONTHS + 1):
        print(f"--- Month {month}/{MONTHS} ---")
        print(f"Starting balance: ${balance:,.2f}")

        labels, expenses = generate_expenses()
        total = total_expenses(expenses)
        will_go_broke = is_over_budget(balance, expenses)

        guess_broke = not read_yes_no("Will you survive this month's expenses? (y/n): ")
        rounds_played = month
        if guess_broke == will_go_broke:
            guess_points += 10
            correct_guesses += 1
            print("Correct guess! +10 points")
        else:
            print("Wrong guess.")

        print("Expenses this month:")
        for label, amount in zip(labels, expenses):
            print(f"  {label}: ${amount:,.2f}")
        print(f"  Total: ${total:,.2f}")

        if will_go_broke:
            print(f"\nYou couldn't cover ${total:,.2f} in expenses with ${balance:,.2f}. You went broke!")
            break

        leftover = remaining_budget(balance, expenses)
        carry = min(leftover, income * 0.5)
        balance = income + carry
        months_survived = month
        print(f"Balance carried into next month: ${balance:,.2f}\n")
    else:
        months_survived = MONTHS
        print("You made it through all 12 months!")

    score = months_survived * 50 + guess_points + max(0, round(balance / 10))
    print("\n=== Game Over ===")
    print(f"Months survived: {months_survived}/{MONTHS}")
    print(f"Correct guesses: {correct_guesses}/{rounds_played}")
    print(f"Final score: {score}")

    player = input("\nEnter your name for the leaderboard (blank to skip): ").strip()
    if player:
        record_score("budget_survival", player, score)
    print()
    print_leaderboard("budget_survival")


if __name__ == "__main__":
    try:
        play()
    except (KeyboardInterrupt, EOFError):
        print("\nThanks for playing!")
