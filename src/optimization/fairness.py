def normalize(payoffs):
    min_val = min(payoffs)
    return [p - min_val + 1 for p in payoffs]


def jain_fairness(payoffs):
    n = len(payoffs)
    numerator = sum(payoffs) ** 2
    denominator = n * sum([p**2 for p in payoffs])

    if denominator == 0:
        return 0

    return numerator / denominator