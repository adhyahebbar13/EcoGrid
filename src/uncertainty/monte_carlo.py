def monte_carlo_evaluation(profile, agents, payoff_fn, simulations=100):
    total_payoff = [0, 0, 0]

    for _ in range(simulations):
        payoff = payoff_fn(profile, agents)
        total_payoff = [
            total_payoff[i] + payoff[i] for i in range(len(payoff))
        ]

    avg_payoff = [p / simulations for p in total_payoff]

    return avg_payoff