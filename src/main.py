from agents.agent import Agent
from game.strategy import generate_strategy_profiles
from game.payoff import compute_payoff_stochastic
from game.payoff import compute_payoff_deterministic
from game.equilibrium import find_nash_equilibria
from learning.best_response import run_best_response_dynamics
from learning.rl_agent import RLAgent, run_q_learning
from uncertainty.monte_carlo import monte_carlo_evaluation
from optimization.fairness import jain_fairness
from optimization.fairness import normalize
from optimization.mechanism import find_optimal_tax
from optimization.pareto import pareto_front
import matplotlib.pyplot as plt

FAIRNESS_THRESHOLD = 0.6

def main():
    # Define agents
    industry_A = RLAgent("Industry A", ["High", "Low"])
    industry_B = RLAgent("Industry B", ["High", "Low"])
    government = RLAgent("Government", ["Tax", "NoTax"])

    agents = [industry_A, industry_B, government]

    # Generate all strategy profiles
    profiles = generate_strategy_profiles(agents)

    print("All Strategy Profiles:")
    for p in profiles:
        print(p)

    # Compute Nash equilibria
    equilibria = find_nash_equilibria(profiles, agents, compute_payoff_deterministic)

    print("\nNash Equilibria:")
    for eq in equilibria:
     payoff = compute_payoff_deterministic(eq, agents)
     print(f"Equilibrium: {eq} -> Payoff: {payoff}")
    
    print("\n--- Adaptive Learning Simulation ---")

    history = run_best_response_dynamics(agents, compute_payoff_deterministic)

    for step, state in enumerate(history):
     print(f"Step {step}: {state}")


    print("\n--- Q-Learning Simulation ---")

    final_state = run_q_learning(agents, compute_payoff_stochastic)

    print("Learned Final State:", final_state)

    print("\n--- Monte Carlo Evaluation of Equilibrium ---")

    for eq in equilibria:
      avg = monte_carlo_evaluation(eq, agents, compute_payoff_stochastic)
      print(f"Equilibrium {eq} -> Expected Payoff: {avg}")


    print("\n--- Monte Carlo Evaluation of RL Result ---")
    avg_rl = monte_carlo_evaluation(final_state, agents, compute_payoff_stochastic)
    print(f"RL State {final_state} -> Expected Payoff: {avg_rl}")


    print("\n--- Fairness Evaluation (Deterministic) ---")

    for eq in equilibria:
      payoff = compute_payoff_deterministic(eq, agents)
      normalized = normalize(avg)
      fairness = jain_fairness(normalized)

      print(f"Equilibrium {eq}")
      print(f"Payoff: {payoff}")
      print(f"Fairness: {round(fairness, 3)}\n")

    print("\n--- Fairness Evaluation (Monte Carlo) ---")

    for eq in equilibria:
      avg = monte_carlo_evaluation(eq, agents, compute_payoff_stochastic)
      fairness = jain_fairness(avg)

      print(f"Equilibrium {eq}")
      print(f"Expected Payoff: {avg}")
      print(f"Fairness: {round(fairness, 3)}\n")
    
    print("\n--- Fair Equilibria ---")

    for eq in equilibria:
      avg = monte_carlo_evaluation(eq, agents, compute_payoff_stochastic)
      fairness = jain_fairness(avg)

      if fairness >= FAIRNESS_THRESHOLD:
        print(f"Accepted: {eq} (Fairness: {round(fairness,3)})")
      else:
        print(f"Rejected: {eq} (Fairness: {round(fairness,3)})")
    
    print("\n--- Fairness of RL Result ---")
    rl_avg = monte_carlo_evaluation(final_state, agents, compute_payoff_stochastic)
    rl_fairness = jain_fairness(rl_avg)

    print(f"RL State {final_state}")
    print(f"Expected Payoff: {rl_avg}")
    print(f"Fairness: {round(rl_fairness, 3)}") 

    print("\n--- Mechanism Design: Tax Optimization ---")

    results = find_optimal_tax(
      agents,
      profiles,
      compute_payoff_deterministic,
      compute_payoff_stochastic
    )

    for r in results:
      print(f"Tax: {r['tax']}, Eq: {r['equilibrium']}, Fairness: {round(r['fairness'],3)}")


    print(f"\nSummary:")
    print(f"Nash: {equilibria}")
    print(f"RL: {final_state}") 

    best = max(results, key=lambda x: x["fairness"])

    print("\n--- BEST POLICY FOUND ---")
    print(f"Tax: {best['tax']}")
    print(f"Equilibrium: {best['equilibrium']}")
    print(f"Fairness: {round(best['fairness'],3)}")
    print(f"Payoff: {best['payoff']}")

    pareto = pareto_front(results)

    print("\n--- PARETO OPTIMAL POLICIES ---")

    for p in pareto:
       print(f"Tax: {p['tax']}, Fairness: {round(p['fairness'],3)}, Utility: {round(p['utility'],2)}")

    fairness_vals = [r["fairness"] for r in results]
    utility_vals = [r["utility"] for r in results]

    pareto_fairness = [p["fairness"] for p in pareto]
    pareto_utility = [p["utility"] for p in pareto]

    plt.scatter(fairness_vals, utility_vals, label="All Policies")
    plt.scatter(pareto_fairness, pareto_utility, color='red', label="Pareto Front")

    plt.xlabel("Fairness")
    plt.ylabel("Utility")
    plt.title("Pareto Frontier")
    plt.legend()
    plt.show()
    
    
    
    
    

if __name__ == "__main__":
    main()