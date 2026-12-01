"""Run the simulation."""
import numpy as np
from scipy.integrate import solve_ivp

from .model import rhs


def simulate(p, max_step=None):
    """Simulate from rest. Returns (t, x) as numpy arrays."""
    kwargs = {"rtol": 1e-8, "atol": 1e-10}
    if max_step is not None:
        kwargs["max_step"] = max_step
    sol = solve_ivp(lambda t, y: rhs(t, y, p), [0.0, p["t_end"]], [0.0, 0.0], **kwargs)
    return sol.t, sol.y[0]


def simulate_euler(p, dt):
    """Forward Euler, for comparison only."""
    n = int(round(p["t_end"] / dt))
    t = np.linspace(0.0, n * dt, n + 1)
    x = np.zeros(n + 1)
    v = 0.0
    for i in range(n):
        dx, dv = rhs(t[i], [x[i], v], p)
        x[i + 1] = x[i] + dt * dx
        v = v + dt * dv
    return t, x
