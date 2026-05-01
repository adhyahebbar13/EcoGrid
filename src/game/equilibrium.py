def is_nash_equilibrium(profile, agents, payoff_fn):
    current_payoff = payoff_fn(profile, agents)

    for i, agent in enumerate(agents):
        for strategy in agent.strategies:

            # create new profile with one deviation
            new_profile = list(profile)
            new_profile[i] = strategy
            new_profile = tuple(new_profile)

            new_payoff = payoff_fn(new_profile, agents)

            # if agent can improve → not equilibrium
            if new_payoff[i] > current_payoff[i]:
                return False

    return True


def find_nash_equilibria(profiles, agents, payoff_fn):
    equilibria = []

    for profile in profiles:
        if is_nash_equilibrium(profile, agents, payoff_fn):
            equilibria.append(profile)

    return equilibria