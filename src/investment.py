def future_value(principal, annual_rate, years):
    return principal * (1 + annual_rate) ** years


def compound_interest(principal, annual_rate, years, compounds_per_year=1):
    amount = principal * (1 + annual_rate / compounds_per_year) ** (compounds_per_year * years)
    return amount - principal


def total_return(initial_value, final_value):
    return (final_value - initial_value) / initial_value


def future_value_of_contributions(monthly_contribution, annual_rate, years):
    monthly_rate = annual_rate / 12
    months = years * 12
    if monthly_rate == 0:
        return monthly_contribution * months
    return monthly_contribution * (((1 + monthly_rate) ** months - 1) / monthly_rate)
