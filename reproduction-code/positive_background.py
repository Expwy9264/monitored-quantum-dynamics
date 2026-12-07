"""Exact exponent and finite-use comparisons for the one-count amplifier.

Requires NumPy and SciPy. Run python positive_background.py.
The Bayes risks are computed by deterministic probability recursion and LP.
"""

import argparse
import csv
import math
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, linprog
from scipy.sparse import coo_matrix
from scipy.special import expit


@dataclass(frozen=True)
class Model:
    q: float = 0.8
    p0: float = 0.10
    p1: float = 0.35
    energy: float = 0.10

    def __post_init__(self):
        if not (0.5 < self.q < 1 and 0 < self.p0 < self.p1 < 1 and 0 <= self.energy <= 1):
            raise ValueError("Require 1/2 < q < 1, 0 < p0 < p1 < 1, 0 <= energy <= 1.")

    @property
    def a0(self):
        return self.q * (1 - self.q)

    @property
    def a1(self):
        return 2 * self.q * self.a0

    @property
    def increment(self):
        return self.a1 - self.a0

    @property
    def log_steps(self):
        return math.log1p(-self.p1) - math.log1p(-self.p0), math.log(self.p1 / self.p0)

    def a(self, energy):
        return self.a0 + self.increment * energy

    def coin_affinity(self, s):
        down, up = self.log_steps
        return (1 - self.p0) * math.exp(s * down) + self.p0 * math.exp(s * up)

    def info(self, a, s):
        return -math.log1p(a * (self.coin_affinity(s) - 1))

    def divergences(self):
        down, up = self.log_steps
        return (-(1 - self.p0) * down - self.p0 * up,
                (1 - self.p1) * down + self.p1 * up)

    def rates(self, *, right_limit=False):
        down, up = self.log_steps
        s_star = math.log(-(1 - self.p0) * down / (self.p0 * up)) / (up - down)
        peak = self.info(self.a1, s_star)
        d0, d1 = self.divergences()
        a = self.a(self.energy)
        left = right = s_star
        if s_star * a * d0 < peak:
            left = brentq(lambda s: self.info(self.a1, s) - s * a * d0, s_star, 1)
        if (1 - s_star) * a * d1 < peak:
            right = brentq(lambda s: self.info(self.a1, s) - (1 - s) * a * d1, 0, s_star)
        gamma0, gamma1 = self.info(self.a1, left), self.info(self.a1, right)
        independent = self.info(a, s_star)
        exact = min(gamma0, gamma1) if self.energy > 0 or right_limit else independent
        saturation = (max(peak / (s_star * d0), peak / ((1 - s_star) * d1))
                      - self.a0) / self.increment
        return exact, independent, peak, gamma0, gamma1, left, right, saturation


def advance(weights, a, p):
    size = weights.shape[0]
    result = np.zeros((size + 1, size + 1))
    result[:size, :size] = weights * (1 - a)
    result[1:, :size] += weights * a * (1 - p)
    result[:size, 1:] += weights * a * p
    return result


def threshold_action(p0, p1, distance, energy, baseline_fraction):
    # Allocate both hypothesis-specific budgets in order of threshold priority.
    # At the threshold there can be one partially excited number probe.
    baseline = baseline_fraction * energy
    order = np.flatnonzero((p0 + p1).ravel() > 0)
    order = order[np.argsort(distance.ravel()[order], kind="stable")]
    action = np.full(p0.shape, baseline)
    if len(order) == 0 or baseline == 1:
        return action
    first, second = p0.ravel()[order], p1.ravel()[order]
    limit = (energy - baseline) / (1 - baseline)
    used0, used1 = np.cumsum(first), np.cumsum(second)
    cutoff = min(np.searchsorted(used0, limit, side="right"),
                 np.searchsorted(used1, limit, side="right"))
    action.flat[order[:cutoff]] = 1.0
    if cutoff < len(order):
        remaining0 = limit - (used0[cutoff - 1] if cutoff else 0.0)
        remaining1 = limit - (used1[cutoff - 1] if cutoff else 0.0)
        fraction = min(1.0, remaining0 / first[cutoff] if first[cutoff] else 1.0,
                       remaining1 / second[cutoff] if second[cutoff] else 1.0)
        action.flat[order[cutoff]] = baseline + (1 - baseline) * max(0.0, fraction)
    return action


def policy_curves(model, horizons, *, policy="independent", baseline_fraction=0.5):
    down, up = model.log_steps
    weights0 = np.ones((1, 1))
    weights1 = np.ones((1, 1))
    out = {}
    max_cost0 = max_cost1 = 0.0
    d0, d1 = model.divergences()
    baseline_opportunity = model.a(model.energy * baseline_fraction)
    center_speed = 0.45 * baseline_opportunity * (d1 - d0) if policy == "moving" else 0
    for k in range(max(horizons)):
        levels = np.arange(k + 1)
        likelihood = down * levels[:, None] + up * levels[None, :]
        if policy != "independent":
            distance = np.abs(likelihood - center_speed * k)
            energy = threshold_action(weights0, weights1, distance, model.energy,
                                      baseline_fraction)
        else:
            energy = model.energy
        cost0, cost1 = np.sum(weights0 * energy), np.sum(weights1 * energy)
        max_cost0, max_cost1 = max(max_cost0, cost0), max(max_cost1, cost1)
        assert max(cost0, cost1) <= model.energy + 2e-12
        a = model.a(energy)
        weights0 = advance(weights0, a, model.p0)
        weights1 = advance(weights1, a, model.p1)
        if k + 1 in horizons:
            ratio = k + 1
            assert abs(weights0.sum() - 1) < 4e-12 and abs(weights1.sum() - 1) < 4e-12
            risk = 0.5 * np.minimum(weights0, weights1).sum()
            out[ratio] = (risk, -math.log(2 * risk) / ratio, max_cost0, max_cost1)
    return out


def exact_finite_lp(model, uses):
    """Bayes-risk LP in prior-mixture occupancy coordinates."""
    layers = [[(j, k) for j in range(t + 1) for k in range(t - j + 1)]
              for t in range(uses + 1)]
    states = [(t, j, k) for t, layer in enumerate(layers) for j, k in layer]
    indices = {state: i for i, state in enumerate(states)}
    size = len(states) + len(states) - len(layers[-1])
    down, up = model.log_steps
    objective = np.zeros(size)
    equal_rows = list(range(len(states)))
    equal_cols = list(range(len(states)))
    equal_values = [1.0] * len(states)
    equal_rhs = np.zeros(len(states))
    equal_rhs[0] = 1.0
    cap_rows, cap_cols, cap_values = [], [], []
    for index, (t, j, k) in enumerate(states):
        posterior1 = float(expit(j * down + k * up))
        posterior0 = float(expit(-j * down - k * up))
        if t == uses:
            objective[index] = min(posterior0, posterior1)
            continue
        spend = len(states) + index
        posterior_miss = posterior0 * model.p0 + posterior1 * model.p1
        for dj, dk, base, slope in (
            (0, 0, 1 - model.a0, -model.increment),
            (1, 0, model.a0 * (1 - posterior_miss), model.increment * (1 - posterior_miss)),
            (0, 1, model.a0 * posterior_miss, model.increment * posterior_miss),
        ):
            following = indices[t + 1, j + dj, k + dk]
            equal_rows.extend((following, following))
            equal_cols.extend((index, spend))
            equal_values.extend((-base, -slope))
        cap_rows.extend((2 * t, 2 * t + 1, 2 * uses + index, 2 * uses + index))
        cap_cols.extend((spend, spend, spend, index))
        cap_values.extend((2 * posterior0, 2 * posterior1, 1, -1))
    equality = coo_matrix((equal_values, (equal_rows, equal_cols)),
                          shape=(len(states), size)).tocsr()
    cap = coo_matrix((cap_values, (cap_rows, cap_cols)),
                     shape=(2 * uses + size - len(states), size)).tocsr()
    cap_rhs = np.r_[np.full(2 * uses, model.energy), np.zeros(size - len(states))]
    result = linprog(objective, A_eq=equality, b_eq=equal_rhs, A_ub=cap, b_ub=cap_rhs,
                     bounds=(0, None), method="highs")
    if not result.success:
        raise RuntimeError(result.message)
    return float(result.fun)


def run(model, horizons, exact_limit, output):
    exact, independent, peak, left, right, s0, s1, saturation = model.rates()
    print(f"Exponent: adaptive={exact:.9f}, independent={independent:.9f}, peak={peak:.9f}")
    print(f"Vacuum exponent: {model.info(model.a0, s0):.9f}")
    print(f"Directional limits: {left:.9f} at s={s0:.6f}, {right:.9f} at s={s1:.6f}")
    if saturation < 0:
        print("Mean budget for reaching peak exponent: not binding "
              "(condition (5) already holds at E=0)")
    else:
        print(f"Mean budget for reaching peak exponent: {saturation:.9f}")
    independent_data = policy_curves(model, horizons)
    threshold_data = policy_curves(model, horizons, policy="centered")
    moving_data = policy_curves(model, horizons, policy="moving")
    for extreme in (0.0, 1.0):
        edge = Model(model.q, model.p0, model.p1, extreme)
        assert abs(exact_finite_lp(edge, 4) - policy_curves(edge, {4})[4][0]) < 1e-9
    rows = []
    for m in sorted(horizons):
        iid, iid_rate, _, _ = independent_data[m]
        threshold, th_rate, c0, c1 = threshold_data[m]
        moving, moving_rate, move_cost0, move_cost1 = moving_data[m]
        optimum = exact_finite_lp(model, m) if m <= exact_limit else None
        if optimum is not None:
            assert optimum <= min(iid, threshold, moving) + 1e-8
        print(f"M={m:3d} iid={iid:.8g}, threshold={threshold:.8g}, "
              f"moving={moving:.8g}, LP={optimum if optimum is not None else '-'}, "
              f"iid/threshold={iid/threshold:.5f}")
        rows.append((m, iid, threshold, moving, optimum, iid/threshold, iid_rate, th_rate,
                     moving_rate, c0, c1, move_cost0, move_cost1))
    if output:
        with output.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(("calls", "iid_bayes_error", "centered_threshold_bayes_error",
                             "moving_threshold_bayes_error",
                             "optimal_bayes_error_lp", "iid_over_threshold", "iid_rate",
                             "threshold_rate", "moving_rate", "max_centered_cost_h0",
                             "max_centered_cost_h1", "max_moving_cost_h0", "max_moving_cost_h1"))
            writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--q", type=float, default=0.8)
    parser.add_argument("--p0", type=float, default=0.10)
    parser.add_argument("--p1", type=float, default=0.35)
    parser.add_argument("--energy", type=float, default=0.10)
    parser.add_argument("--horizons", type=int, nargs="+", default=[5, 10, 20, 40, 100, 200, 400])
    parser.add_argument("--exact-limit", type=int, default=20)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if min(args.horizons) < 1:
        parser.error("horizons must be positive")
    run(Model(args.q, args.p0, args.p1, args.energy), set(args.horizons), args.exact_limit, args.output)
