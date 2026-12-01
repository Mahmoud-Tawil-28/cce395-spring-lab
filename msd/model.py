"""Equation of motion: m*x'' + c*x' + k*x = F."""


def rhs(t, y, p):
    """Return [x', v'] for state y = [x, v]."""
    x, v = y
    a = (p["F"] - p["c"] * v - p["k"] * x) / p["m"]
    return [v, a]
