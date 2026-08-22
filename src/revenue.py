def gross_profit(revenue, cost):
    return revenue - cost


def profit_margin(revenue, cost):
    return gross_profit(revenue, cost) / revenue


def break_even_units(fixed_costs, price_per_unit, variable_cost_per_unit):
    return fixed_costs / (price_per_unit - variable_cost_per_unit)


def price_for_target_margin(cost, target_margin):
    return cost / (1 - target_margin)
