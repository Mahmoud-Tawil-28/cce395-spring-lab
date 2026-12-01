"""Step-response metrics."""
import numpy as np


def steady_state(t, x):
    """Mean of the last 5% of the response."""
    n = max(1, len(x) // 20)
    return float(np.mean(x[-n:]))


def overshoot(t, x):
    """Percent overshoot."""
    peak = float(np.max(x))
    xss = steady_state(t, x)
    return (peak - xss) / peak * 100.0


def peak_time(t, x):
    """Time of the first maximum, in seconds."""
    return float(t[int(np.argmax(x))])


def settling_time(t, x, band=0.05):
    """Last time the response is outside the band around steady state."""
    xss = steady_state(t, x)
    outside = np.where(np.abs(x - xss) > band * abs(xss))[0]
    if len(outside) == 0:
        return 0.0
    return float(t[outside[-1]])
