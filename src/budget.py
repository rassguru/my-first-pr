def total_expenses(expenses):
    return sum(expenses)


def remaining_budget(income, expenses):
    return income - total_expenses(expenses)


def is_over_budget(income, expenses):
    return total_expenses(expenses) > income
