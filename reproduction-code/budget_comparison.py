"""Independently evaluate the roundwise and total budget qubit example."""

from math import exp, log


def bisect_zero(function, left, right):
    """Find a bracketed zero, allowing either orientation of the signs."""
    left_value = function(left)
    right_value = function(right)
    if left_value * right_value > 0:
        raise ValueError("No sign change on the supplied interval")
    if left_value == 0:
        return left
    if right_value == 0:
        return right
    for _ in range(56):
        middle = (left + right) / 2
        middle_value = function(middle)
        if middle_value == 0:
            return middle
        if left_value * middle_value > 0:
            left, left_value = middle, middle_value
        else:
            right = middle
    return (left + right) / 2


def main():
    eta, energy = 0.8, 0.2
    mu0, mu1 = (0.83, 0.17), (0.33, 0.67)
    increments = tuple(log(y / x) for x, y in zip(mu0, mu1))
    divergence0 = -sum(x * step for x, step in zip(mu0, increments))
    divergence1 = sum(y * step for y, step in zip(mu1, increments))
    budget_kl0 = eta * energy * divergence0
    budget_kl1 = eta * energy * divergence1

    def chernoff(tilt):
        affinity = sum(x * exp(tilt * step) for x, step in zip(mu0, increments))
        return -log(1 - eta + eta * affinity)

    def affinity_slope(tilt):
        return sum(x * exp(tilt * step) * step for x, step in zip(mu0, increments))

    peak_tilt = bisect_zero(affinity_slope, 0, 1)
    peak_rate = chernoff(peak_tilt)
    tilt0 = bisect_zero(lambda s: chernoff(s) - s * budget_kl0, peak_tilt, 1)
    tilt1 = bisect_zero(lambda s: chernoff(s) - (1 - s) * budget_kl1, 0, peak_tilt)
    gamma0, gamma1 = chernoff(tilt0), chernoff(tilt1)
    roundwise_rate = min(gamma0, gamma1)
    total_rate = min(budget_kl0, budget_kl1, peak_rate)

    # Check the crossing evaluation by maximizing the two objectives directly on a grid.
    tilts = [j / 10000 for j in range(10001)]
    grid0 = max(min(chernoff(s), s * budget_kl0) for s in tilts)
    grid1 = max(min(chernoff(s), (1 - s) * budget_kl1) for s in tilts)
    assert 0 <= gamma0 - grid0 < 2e-5
    assert 0 <= gamma1 - grid1 < 2e-5
    assert total_rate > roundwise_rate

    print(f"D0 = {divergence0:.14f}; D1 = {divergence1:.14f}")
    print(f"Peak tilt = {peak_tilt:.14f}; peak exponent = {peak_rate:.14f}")
    print(f"Gamma0 = {gamma0:.14f} at s = {tilt0:.14f}")
    print(f"Gamma1 = {gamma1:.14f} at s = {tilt1:.14f}")
    print(f"Roundwise exponent = {roundwise_rate:.14f}")
    print(f"Total-budget exponent = {total_rate:.14f}")
    print(f"Difference = {total_rate - roundwise_rate:.14f}")


if __name__ == "__main__":
    main()

