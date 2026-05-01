class Agent:
    def __init__(self, name, strategies):
        self.name = name
        self.strategies = strategies

    def __repr__(self):
        return f"Agent({self.name})"