
def best_response(agent_index, current_profile, agents, payoff_fn):
    best_strategy = current_profile[agent_index]
    best_payoff = float('-inf')

    for strategy in agents[agent_index].strategies:
        new_profile = list(current_profile)
        new_profile[agent_index] = strategy
        new_profile = tuple(new_profile)

        payoff = payoff_fn(new_profile, agents)

        if payoff[agent_index] > best_payoff:
            best_payoff = payoff[agent_index]
            best_strategy = strategy

    return best_strategy

import random

def run_best_response_dynamics(agents, payoff_fn, max_iters=50):
    current_profile = tuple(
        random.choice(agent.strategies) for agent in agents
    )

    history = [current_profile]

    for step in range(max_iters):
        new_profile = list(current_profile)

        print(f"\n--- Iteration {step} ---")

        for i in range(len(agents)):
            best_strat = best_response(i, tuple(new_profile), agents, payoff_fn)
            print(f"Agent {agents[i].name} changes to {best_strat}")
            new_profile[i] = best_strat

        new_profile = tuple(new_profile)
        print(f"New profile: {new_profile}")

        history.append(new_profile)

        if new_profile == current_profile:
            print("Converged!")
            break

        current_profile = new_profile

    return history