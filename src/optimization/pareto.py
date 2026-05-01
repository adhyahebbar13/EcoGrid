def is_dominated(a, b):
    """
    Returns True if solution a is dominated by solution b
    """
    return (
        b["fairness"] >= a["fairness"] and
        b["utility"] >= a["utility"] and
        (b["fairness"] > a["fairness"] or b["utility"] > a["utility"])
    )


def pareto_front(results):
    pareto = []

    for r in results:
        dominated = False
        for other in results:
            if is_dominated(r, other):
                dominated = True
                break

        if not dominated:
            pareto.append(r)

    return pareto