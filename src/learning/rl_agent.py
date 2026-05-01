import random


class RLAgent:
    def __init__(self, name, strategies, alpha=0.05, gamma=0.9, epsilon=0.3):
        self.name = name
        self.strategies = strategies
        self.q_table = {}

        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon

    def get_q(self, state, action):
        return self.q_table.get((state, action), 0.0)

    def choose_action(self, state):
        # exploration
        if random.random() < self.epsilon:
            return random.choice(self.strategies)

        # exploitation
        q_values = [self.get_q(state, a) for a in self.strategies]
        max_q = max(q_values)

        best_actions = [
            a for a, q in zip(self.strategies, q_values) if q == max_q
        ]

        return random.choice(best_actions)

    def decay_epsilon(self):
        # controlled decay
        self.epsilon *= 0.995
        self.epsilon = max(0.05, self.epsilon)

    def update_q(self, state, action, reward, next_state):
        current_q = self.get_q(state, action)

        max_future_q = max(
            [self.get_q(next_state, a) for a in self.strategies]
        )

        new_q = current_q + self.alpha * (
            reward + self.gamma * max_future_q - current_q
        )

        self.q_table[(state, action)] = new_q


def run_q_learning(agents, payoff_fn, episodes=3000):
    # initial random state
    state = tuple(random.choice(a.strategies) for a in agents)

    for ep in range(episodes):

        # decay epsilon slowly
        for agent in agents:
            agent.decay_epsilon()

        # ✅ CRITICAL FIX: update ONLY ONE agent per step
        i = random.randint(0, len(agents) - 1)
        agent = agents[i]

        # choose action
        action = agent.choose_action(state)

        # create next state
        new_state = list(state)
        new_state[i] = action
        next_state = tuple(new_state)

        # compute reward (scaled)
        payoff = payoff_fn(next_state, agents)
        reward = payoff[i] / 1000  # VERY IMPORTANT scaling

        # update Q
        agent.update_q(state, action, reward, next_state)

        # move to next state
        state = next_state

    # print AFTER training (not during)
    print("\n--- Final Q-values ---")
    for agent in agents:
        print(f"\n{agent.name}")
        for k, v in agent.q_table.items():
            print(k, round(v, 3))

    return state