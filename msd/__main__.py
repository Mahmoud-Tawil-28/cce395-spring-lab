"""Command line: python -m msd run"""
import argparse
import csv
import os

from .analysis import overshoot, peak_time, settling_time, steady_state
from .config import PARAMS
from .sim import simulate


def main():
    parser = argparse.ArgumentParser(prog="msd")
    parser.add_argument("command", choices=["run"])
    parser.add_argument("--out", default="results")
    args = parser.parse_args()

    t, x = simulate(PARAMS)
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, "step.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["t_s", "x_m"])
        w.writerows(zip(t, x))

    print(f"steady state : {steady_state(t, x):.4f} m")
    print(f"overshoot    : {overshoot(t, x):.2f} %")
    print(f"peak time    : {peak_time(t, x):.3f} s")
    print(f"settling (2%): {settling_time(t, x):.2f} s")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        plt.plot(t, x)
        plt.xlabel("time (s)")
        plt.ylabel("x (m)")
        plt.title("Step response")
        plt.grid(True)
        plt.savefig(os.path.join(args.out, "step.png"), dpi=120)
        print(f"saved        : {args.out}/step.csv, {args.out}/step.png")
    except ImportError:
        print(f"saved        : {args.out}/step.csv (matplotlib not installed, no plot)")


if __name__ == "__main__":
    main()
