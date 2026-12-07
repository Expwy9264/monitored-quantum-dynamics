"""Reproduce the figures and finite-sample checks for the monitored-mode model."""

import argparse
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import linprog, minimize_scalar
from scipy.sparse import lil_matrix


def log_record_prob(q, k):
    return math.lgamma(k + 1) + k * math.log1p(-q) + k * (k + 1) * math.log(q) / 2


def vacuum_energy(q, horizon, epsilon, conditional=False):
    remaining = 1.0
    energy = 0.0
    log_tolerance = 2 * math.log(epsilon)
    for number in range(horizon + 1):
        log_cap = log_tolerance if conditional else log_tolerance - log_record_prob(q, number)
        assigned = remaining if log_cap >= 0 else min(remaining, math.exp(log_cap))
        energy += number * assigned
        remaining -= assigned
        if remaining <= 0:
            return energy
    return energy + (horizon + 1) * remaining


def opportunity(q, energy):
    floor = math.floor(energy)
    fraction = energy - floor
    return 1 - q ** (floor + 1) * (1 - fraction * (1 - q))


def average_budget_miss(q, energy, p, uses, cap, *, relax=False):
    """Minimum null survival for a hard cap, or an uncapped supporting-line relaxation."""
    if cap < 1:
        raise ValueError("the LP uses a positive integer number cap")
    x = {(k, s): k * (k + 1) // 2 + s for k in range(uses + 1) for s in range(k + 1)}
    stages = [(k, s) for k in range(uses) for s in range(k + 1)]
    y = {state: len(x) + j for j, state in enumerate(stages)}
    cost = {state: len(x) + len(y) + j for j, state in enumerate(stages)}
    size = len(x) + len(y) + len(cost)
    objective = np.zeros(size)
    for s in range(uses + 1):
        objective[x[uses, s]] = (1 - p) ** s

    equality = [{x[0, 0]: 1}]
    equality_rhs = [1]
    for k in range(uses):
        for s in range(k + 2):
            row = {x[k + 1, s]: 1}
            if (k, s) in y:
                row.update({x[k, s]: -1, y[k, s]: 1})
            if (k, s - 1) in y:
                row[y[k, s - 1]] = -1
            equality.append(row)
            equality_rhs.append(0)

    inequality = []
    inequality_rhs = []
    slopes = []
    for n in range(cap):
        lo = opportunity(q, n)
        width = (1 - q) * q ** (n + 1)
        if width <= 1e-12:
            raise ValueError("breakpoints are below numerical resolution")
        slopes.append((1 / width, n - lo / width))
    for state in stages:
        xi, yi, ci = x[state], y[state], cost[state]
        upper = 1.0 if relax else opportunity(q, cap)
        inequality.extend(({xi: opportunity(q, 0), yi: -1}, {yi: 1, xi: -upper}))
        inequality_rhs.extend((0, 0))
        for slope, intercept in slopes:
            inequality.append({yi: slope, xi: intercept, ci: -1})
            inequality_rhs.append(0)
    for k in range(uses):
        inequality.append({cost[k, s]: 1 for s in range(k + 1)})
        inequality_rhs.append(energy)

    def sparse(rows):
        matrix = lil_matrix((len(rows), size))
        for i, row in enumerate(rows):
            for j, value in row.items():
                matrix[i, j] = value
        return matrix.tocsr()

    result = linprog(
        objective, A_ub=sparse(inequality), b_ub=inequality_rhs,
        A_eq=sparse(equality), b_eq=equality_rhs, bounds=(0, None), method="highs",
    )
    if not result.success:
        raise RuntimeError(result.message)
    return result.fun


def threshold_policy(q, energy, p, peak, v, theta, uses):
    baseline, high = opportunity(q, 0), opportunity(q, peak)
    assert math.exp(theta * v) * (1 - baseline + baseline * math.exp(-theta)) <= 1
    assert math.exp(-math.log1p(-p) * v) * (1 - p * high) < 1
    threshold = math.log(peak / energy) / theta
    null = np.ones(1)
    tilted = np.ones(1)
    log_miss = 0
    rates = []
    peak_average = 0
    alt_average = 0
    r = 1 - p
    for k in range(uses):
        use_high = v * k - np.arange(k + 1) > threshold
        peak_average = max(peak_average, peak * np.sum(null[use_high]))
        a = np.where(use_high, high, baseline)
        alt_average = max(alt_average,
                          peak * math.exp(log_miss) * float(np.sum(tilted[use_high])))
        next_null = np.zeros(k + 2)
        next_null[:-1] = null * (1 - a)
        next_null[1:] += null * a
        null = next_null
        next_tilted = np.zeros(k + 2)
        next_tilted[:-1] = tilted * (1 - a)
        next_tilted[1:] += tilted * a * r
        total = np.sum(next_tilted)
        log_miss += math.log(total)
        tilted = next_tilted / total
        rates.append(-log_miss / (k + 1))
    assert peak_average <= energy + 1e-12
    assert alt_average <= energy + 1e-12
    return np.array(rates), peak_average


def verify():
    for epsilon in (0.07, 0.2, 0.55):
        for m in range(21):
            depth = min(m + 1, math.floor(epsilon ** -2))
            exact = depth - epsilon ** 2 * depth * (depth + 1) / 2
            assert math.isclose(vacuum_energy(0.82, m, epsilon, True), exact, abs_tol=1e-10)
    for p in (0.02, 0.17, 0.5):
        predicted = (1 - 9 * p / 16) ** 2 - 9 * p ** 2 / 256
        capped = average_budget_miss(0.5, 0.25, p, 2, 1)
        relaxed = average_budget_miss(0.5, 0.25, p, 2, 2, relax=True)
        assert math.isclose(capped, predicted, abs_tol=1e-10)
        assert math.isclose(relaxed, predicted, abs_tol=1e-10)
    for q in (0.35, 0.82, 0.96):
        for m in (1, 4, 10):
            for epsilon in (1e-6, 0.03, 0.3):
                k = 0
                while log_record_prob(q, k) > 2 * math.log(epsilon):
                    k += 1
                level = min(m + 1, k)
                energy = vacuum_energy(q, m, epsilon)
                assert level - (1 - math.exp(-1)) ** -2 <= energy <= level + 1e-10
    print("Verified vacuum frontiers and exact two-call averaged optima.")
    print(" M    cap-8 upper miss    uncapped lower miss    independent miss")
    for m in (2, 4, 8, 12, 20, 30):
        upper = average_budget_miss(0.7, 0.2, 0.25, m, 8)
        lower = average_budget_miss(0.7, 0.2, 0.25, m, 8, relax=True)
        independent = (1 - 0.25 * opportunity(0.7, 0.2)) ** m
        assert lower <= upper + 1e-8 and upper <= independent + 1e-8
        print(f"{m:2d}    {upper:.9g}          {lower:.9g}          {independent:.9g}")
    q, p0, p1 = 0.8, 0.1, 0.35
    a0, a1 = q * (1 - q), 2 * q * q * (1 - q)

    def chernoff(a, s):
        coefficient = p0 ** (1 - s) * p1 ** s + (1 - p0) ** (1 - s) * (1 - p1) ** s
        return -math.log1p(a * (coefficient - 1))

    def divergence(p, r):
        return p * math.log(p / r) + (1 - p) * math.log((1 - p) / (1 - r))

    s = minimize_scalar(lambda weight: -chernoff(a0, weight), bounds=(0, 1),
                        method="bounded").x
    vacuum = chernoff(a0, s)
    lower = min(chernoff(a1, s), s * a0 * divergence(p0, p1),
                (1 - s) * a0 * divergence(p1, p0))
    assert lower > vacuum
    print(f"One-count model with positive background {p0} versus {p1}: "
          f"vacuum exponent={vacuum:.7f}, achievable lower bound={lower:.7f}")


def save_figure(directory):
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
        "axes.spines.right": False, "pdf.fonttype": 42,
    })
    horizon = np.arange(1, 501)
    fig, axes = plt.subplots(1, 2, figsize=(8.3, 3.05), layout="constrained")
    colors = ("#256582", "#a75532")
    for ax, tolerance in zip(axes, (0.15, 0.05)):
        for conditional, label, color in zip((False, True), ("Joint", "Conditional"), colors):
            values = [vacuum_energy(0.82, int(m), tolerance, conditional) for m in horizon]
            ax.plot(horizon, values, linewidth=2.1, label=label, color=color)
        ax.set(xscale="log", yscale="log", xlabel="Horizon $m$", title=rf"$\epsilon={tolerance}$")
        ax.grid(alpha=0.18, which="both")
    axes[0].set_ylabel("Minimum readout mean number")
    axes[0].legend(loc="upper left", frameon=False)
    fig.savefig(directory / "frontiers.pdf", bbox_inches="tight")
    plt.close(fig)

    q, p, peak = 0.8, 0.6, 1
    lam = -math.log1p(-p)
    rate_vacuum = -math.log1p(-p * opportunity(q, 0))
    rate_peak = -math.log1p(-p * opportunity(q, peak))
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.30), layout="constrained")
    budget = np.linspace(0, 1, 220)
    averaged = np.minimum([lam * opportunity(q, float(e)) for e in budget], rate_peak)
    history = [-math.log1p(-p * opportunity(q, float(e))) for e in budget]
    axes[0].plot(budget, averaged, linewidth=2, color=colors[0], label="Averaged cap")
    axes[0].plot(budget, history, linewidth=2, color=colors[1], label="History-wise cap")
    axes[0].scatter([0], [averaged[0]], edgecolors=colors[0], facecolors="white", zorder=3)
    axes[0].scatter([0], [rate_vacuum], color=colors[0], zorder=3)
    axes[0].set(xlabel="Mean budget $E$", ylabel="Error exponent", xlim=(-0.055, 1.02))
    axes[0].legend(loc="lower right", frameon=False)

    uses = 3000
    indices = np.arange(1, uses + 1)
    axes[1].axhline(rate_vacuum, linestyle="--", color="0.5", label="Vacuum")
    for budget, color in zip((0.04, 0.0025), colors):
        rates, maximum_mean = threshold_policy(q, budget, p, peak, 0.18, 0.23, uses)
        axes[1].plot(indices, rates, color=color, linewidth=2, label=rf"$E={budget}$")
        print(f"Threshold E={budget}: max mean={maximum_mean:.6g}; "
              f"exponent at {uses} uses={rates[-1]:.6g}")
    axes[1].set(xscale="log", xlabel="Calls $M$", ylabel="Finite-horizon rate")
    axes[1].legend(loc="upper left", frameon=False)
    for ax, label in zip(axes, ("(a)", "(b)")):
        ax.text(-0.12, 1.02, label, transform=ax.transAxes, fontweight="bold")
        ax.grid(alpha=0.16)
    fig.savefig(directory / "exponents.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    verify()
    save_figure(args.output)
