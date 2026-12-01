"""Expected values come from MODEL.md (hand calculation), never from the simulation."""
import pytest

from msd.analysis import overshoot, peak_time, settling_time, steady_state
from msd.config import PARAMS
from msd.model import rhs
from msd.sim import simulate


@pytest.fixture(scope="module")
def response():
    return simulate(PARAMS)


def test_A1_rest_acceleration():
    # At rest, the only force is F, so a = F / m.
    assert rhs(0.0, [0.0, 0.0], PARAMS)[1] == pytest.approx(1.0)


def test_A2_steady_state(response):
    t, x = response
    assert steady_state(t, x) == pytest.approx(0.25, abs=0.002)


def test_A3_overshoot(response):
    t, x = response
    assert overshoot(t, x) == pytest.approx(52.7, abs=0.5)


def test_A4_peak_time(response):
    t, x = response
    assert peak_time(t, x) == pytest.approx(1.603, abs=0.005)


def test_A5_settling_time(response):
    t, x = response
    assert settling_time(t, x) == pytest.approx(9.80, abs=0.10)


def test_A6_convergence():
    t1, x1 = simulate(PARAMS, max_step=0.001)
    t2, x2 = simulate(PARAMS, max_step=0.0005)
    assert overshoot(t1, x1) == pytest.approx(overshoot(t2, x2), abs=0.05)
