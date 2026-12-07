# Popular Summary

**Energy-constrained certification of monitored quantum dynamics**

Quantum computers, sensors, and communication devices need to be checked while they run. A
monitored reset or correction can fail quietly: the error appears only on a rare measurement
record, so the check itself costs energy. This paper asks how a device should spend a fixed average
amount of probe energy to catch such a fault, and how the best strategy changes when the device is
allowed to react to each record.

We show that, under natural assumptions about the monitored operation, the best quantum strategy is
exactly equivalent to a classical experiment: each probe either produces a useful record, with a
probability set by its energy, or produces nothing. This makes the problem computable. The best
error rate has a sharp change when a tiny amount of probe energy becomes available, even though no
useful record occurs when the energy is exactly zero. For many possible faults, one adaptive
strategy can meet all of the per-fault energy budgets at once. We also analyze a bosonic amplifier,
where the energy needed to hide a signal grows differently depending on how the dark record is
defined. The results help decide whether a certification budget is better spent on more probes or on
higher-energy probes.
