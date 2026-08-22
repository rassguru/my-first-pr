import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from investment import (
    future_value,
    compound_interest,
    total_return,
    future_value_of_contributions,
)


def test_future_value():
    assert future_value(1000, 0.10, 2) == 1210.0000000000002


def test_compound_interest_annual():
    assert compound_interest(1000, 0.10, 1) == 100.0


def test_compound_interest_monthly():
    result = compound_interest(1000, 0.12, 1, compounds_per_year=12)
    assert round(result, 2) == 126.83


def test_total_return_gain():
    assert total_return(1000, 1200) == 0.2


def test_total_return_loss():
    assert total_return(1000, 800) == -0.2


def test_future_value_of_contributions_zero_rate():
    assert future_value_of_contributions(100, 0, 10) == 12000


def test_future_value_of_contributions_with_growth():
    result = future_value_of_contributions(500, 0.07, 30)
    assert round(result, 2) == 609985.5
