import random
GLOBAL_TAX=80
def compute_payoff_stochastic(profile, agents):
    industry_A, industry_B, government = profile

    # --- Industry A ---
    base_profit_A = 120 if industry_A == "High" else 50
    emission_A = 50 if industry_A == "High" else 20

    # --- Industry B ---
    base_profit_B = 110 if industry_B == "High" else 45
    emission_B = 40 if industry_B == "High" else 15

    # --- Introduce uncertainty ---
    emission_A += random.gauss(0, 5)   # noise
    emission_B += random.gauss(0, 5)

    profit_A = base_profit_A + random.gauss(0, 10)
    profit_B = base_profit_B + random.gauss(0, 10)

    # --- Government ---
    tax_value = GLOBAL_TAX  # external parameter
    tax = tax_value if government == "Tax" else 0
    total_emissions = emission_A + emission_B

    penalty = 1.2 * total_emissions

    # Utilities
    U_A = profit_A - penalty - tax
    U_B = profit_B - penalty - tax
    U_G = tax - 0.3 * total_emissions

    return [U_A, U_B, U_G]

def compute_payoff_deterministic(profile, agents):
    industry_A, industry_B, government = profile

    profit_A = 120 if industry_A == "High" else 50
    emission_A = 50 if industry_A == "High" else 20

    profit_B = 110 if industry_B == "High" else 45
    emission_B = 40 if industry_B == "High" else 15

    tax = 80 if government == "Tax" else 0

    total_emissions = emission_A + emission_B
    penalty = 1.2 * total_emissions

    U_A = profit_A - penalty - tax
    U_B = profit_B - penalty - tax
    U_G = tax - 0.3 * total_emissions

    return [U_A, U_B, U_G]