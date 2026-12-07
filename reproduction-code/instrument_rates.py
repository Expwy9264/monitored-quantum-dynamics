"""Reproduce the thermal-qubit collision rates in Figure 1."""

import argparse
import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq, minimize_scalar


ETA = 0.65
P0, P1 = 0.10, 0.35
MARK0 = np.array([1 - P0, P0])
MARK1 = np.array([1 - P1, P1])
LOG_RATIO = np.log(MARK1 / MARK0)
D0 = -float(MARK0 @ LOG_RATIO)
D1 = float(MARK1 @ LOG_RATIO)


def opportunity(energy, bath_excitation):
    return ETA * (bath_excitation + (1 - 2 * bath_excitation) * energy)


def chernoff(opportunity_rate, tilt):
    missing_affinity = -float(MARK0 @ np.expm1(tilt * LOG_RATIO))
    return -math.log1p(-opportunity_rate * missing_affinity)


def common_support_rates(energy, bath_excitation, *, right_limit=False):
    a = opportunity(energy, bath_excitation)
    peak = opportunity(1, bath_excitation)
    tilt = minimize_scalar(
        lambda s: -chernoff(peak, s),
        bounds=(0, 1),
        method="bounded",
        options={"xatol": 1e-13},
    ).x
    iid_rate = chernoff(a, tilt)
    if a == 0 or (energy == 0 and not right_limit):
        return iid_rate, iid_rate

    peak_rate = chernoff(peak, tilt)
    directional0, directional1 = peak_rate, peak_rate
    if tilt * a * D0 < peak_rate:
        crossing = brentq(lambda s: chernoff(peak, s) - s * a * D0, tilt, 1)
        directional0 = crossing * a * D0
    if (1 - tilt) * a * D1 < peak_rate:
        crossing = brentq(lambda s: chernoff(peak, s) - (1 - s) * a * D1, 0, tilt)
        directional1 = (1 - crossing) * a * D1
    return min(directional0, directional1), iid_rate


def disjoint_log_survival(energy, max_calls):
    """Iterate the unresolved mass in log space, including its geometric tail."""
    log_mass = 0.0
    log_budget = math.log(energy)
    log_peak_factor = math.log1p(-ETA)
    for _ in range(max_calls):
        if log_mass <= log_budget:
            log_mass += log_peak_factor
        else:
            log_mass += math.log1p(-ETA * math.exp(log_budget - log_mass))
        yield log_mass


def verify():
    vacuum, _ = common_support_rates(0, 0.20)
    right, _ = common_support_rates(0, 0.20, right_limit=True)
    at_small_energy, _ = common_support_rates(1e-8, 0.20)
    cold, _ = common_support_rates(1e-8, 0)
    assert right > vacuum
    assert math.isclose(right, at_small_energy, abs_tol=1e-9)
    assert math.isclose(cold / 1e-8, ETA * min(D0, D1), rel_tol=1e-6)

    # Eq. (12) boundary checks: eta multiplies both vacuum and excited effects.
    assert math.isclose(opportunity(0, 0.5), ETA / 2)
    assert math.isclose(opportunity(1, 0.5), ETA / 2)
    assert math.isclose(opportunity(0, 0), 0.0)
    assert math.isclose(opportunity(1, 0), ETA)
    assert math.isclose(opportunity(0, 0.20), ETA * 0.20)
    assert math.isclose(opportunity(1, 0.20), ETA * 0.80)

    for energy in (0.10, 0.03, 0.01, 0.003):
        onset = math.ceil((1 - energy) / (ETA * energy))
        for m, log_mass in enumerate(disjoint_log_survival(energy, onset + 10), 1):
            closed_form = (
                math.log1p(-ETA * energy * min(m, onset))
                + max(0, m - onset) * math.log1p(-ETA)
            )
            assert math.isclose(log_mass, closed_form, rel_tol=1e-11, abs_tol=1e-11)
    print(f"Warm bath at E=0: exponent {vacuum:.9f}; right limit {right:.9f}")
    print(f"Cold bath near zero: adaptive slope {ETA * min(D0, D1):.9f}")
    print(f"Disjoint marks: peak rate {-math.log1p(-ETA):.9f}, scaled onset {1 / ETA:.9f}")
    print("The finite-horizon recurrence agrees with the closed form.")


def generate(output_dir):
    figure, (left, right) = plt.subplots(1, 2, figsize=(8.6, 3.45), layout="constrained")
    fieldnames = (
        "regime", "bath_excitation", "energy", "calls", "energy_times_calls",
        "adaptive_rate", "independent_rate", "log_unresolved_mass",
    )
    with (output_dir / "instrument-rates.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        energies = np.linspace(0, 1, 201)
        for bath, color in ((0, "#236583"), (0.20, "#a85430")):
            rates = []
            for energy in energies:
                adaptive, iid = common_support_rates(energy, bath, right_limit=True)
                rates.append((adaptive, iid))
                writer.writerow({
                    "regime": "common-support-right-limit" if energy == 0 else "common-support",
                    "bath_excitation": bath, "energy": energy, "adaptive_rate": adaptive,
                    "independent_rate": iid,
                })
            adaptive, iid = np.array(rates).T
            vacuum, _ = common_support_rates(0, bath)
            writer.writerow({
                "regime": "common-support-at-zero", "bath_excitation": bath, "energy": 0,
                "adaptive_rate": vacuum, "independent_rate": vacuum,
            })
            left.plot(energies, adaptive, color=color, label=f"$r={bath:g}$, adaptive")
            left.plot(energies, iid, color=color, linestyle="--", label=f"$r={bath:g}$, independent")
            if bath:
                left.scatter(0, adaptive[0], facecolors="white", edgecolors=color, zorder=5)
                left.scatter(0, vacuum, color=color, zorder=5)

        peak_rate = -math.log1p(-ETA)
        right.axhline(peak_rate, color="#555555", linewidth=1, linestyle="--", label="Peak rate")
        tau = np.linspace(0, 8, 400)
        fluid = peak_rate * np.maximum(0, 1 - 1 / (ETA * tau[1:]))
        right.plot(tau, np.r_[0, fluid], color="#111111", linestyle=":", label="Scaling limit")
        for energy, color in ((0.10, "#a85430"), (0.03, "#85628c"),
                              (0.01, "#438168"), (0.003, "#236583")):
            scaled_calls = []
            rates = []
            for calls, log_mass in enumerate(disjoint_log_survival(energy, int(8 / energy)), 1):
                scaled_calls.append(energy * calls)
                rates.append(-log_mass / calls)
                writer.writerow({
                    "regime": "disjoint-marks", "bath_excitation": 0, "energy": energy,
                    "calls": calls, "energy_times_calls": scaled_calls[-1],
                    "adaptive_rate": rates[-1], "log_unresolved_mass": log_mass,
                })
            right.plot(scaled_calls, rates, color=color, label=f"$E={energy:g}$")

    left.set(xlabel="Mean budget $E$", ylabel="Asymptotic exponent per call",
             xlim=(-0.035, 1.02), title="(a) Overlapping fault laws")
    right.set(xlabel="Scaled calls $ME$", ylabel="Finite-horizon exponent per call",
              xlim=(0, 8), ylim=(-0.035, 1.13), title="(b) Disjoint fault laws")
    left.legend(frameon=False, fontsize=8, loc="lower right")
    right.legend(frameon=False, fontsize=8, ncol=2, loc="lower right")
    for axes in (left, right):
        axes.spines[["right", "top"]].set_visible(False)
        axes.grid(alpha=0.16)
    figure.savefig(output_dir / "instrument-rates.pdf")
    plt.close(figure)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    verify()
    generate(args.output_dir)

