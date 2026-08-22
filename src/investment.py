def future_value(principal, annual_rate, years):
    return principal * (1 + annual_rate) ** years


def compound_interest(principal, annual_rate, years, compounds_per_year=1):
    amount = principal * (1 + annual_rate / compounds_per_year) ** (compounds_per_year * years)
    return amount - principal


def total_return(initial_value, final_value):
    return (final_value - initial_value) / initial_value
