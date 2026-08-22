import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from budget import total_expenses, remaining_budget, is_over_budget


def test_total_expenses():
    assert total_expenses([100, 200, 50]) == 350


def test_total_expenses_empty():
    assert total_expenses([]) == 0


def test_remaining_budget():
    assert remaining_budget(1000, [200, 300]) == 500


def test_is_over_budget_true():
    assert is_over_budget(500, [300, 300]) is True


def test_is_over_budget_false():
    assert is_over_budget(1000, [300, 300]) is False
