import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from revenue import gross_profit, profit_margin, break_even_units, price_for_target_margin


def test_gross_profit():
    assert gross_profit(1000, 600) == 400


def test_profit_margin():
    assert profit_margin(1000, 600) == 0.4


def test_break_even_units():
    assert break_even_units(1000, 50, 30) == 50


def test_price_for_target_margin():
    assert price_for_target_margin(60, 0.4) == 100
