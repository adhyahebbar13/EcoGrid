from game.equilibrium import find_nash_equilibria
from optimization.fairness import jain_fairness
from uncertainty.monte_carlo import monte_carlo_evaluation


def find_optimal_tax(agents, profiles, payoff_fn_det, payoff_fn_stoch):
    results = []

    for tax in range(0, 150, 10):

        # update global tax
        import game.payoff as payoff_module
        payoff_module.GLOBAL_TAX = tax

        equilibria = find_nash_equilibria(profiles, agents, payoff_fn_det)

        for eq in equilibria:
            avg = monte_carlo_evaluation(eq, agents, payoff_fn_stoch)
            fairness = jain_fairness(avg)
            total_utility=sum(avg)

            results.append({
                "tax": tax,
                "utility":total_utility,
                "equilibrium": eq,
                "fairness": fairness,
                "payoff": avg
            })

    return results