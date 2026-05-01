from itertools import product

def generate_strategy_profiles(agents):
    strategy_lists = [agent.strategies for agent in agents]
    profiles = list(product(*strategy_lists))
    return profiles