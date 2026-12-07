# monitored-quantum-dynamics

**Energy-constrained certification of monitored quantum dynamics**
Yue Wang, Sichuan University

This repository contains the manuscript, the Supplemental Material, the LaTeX source, and the
reproduction package for the paper. The current version is **v2.0.0** (7 December 2026).

## Versions

| Version | Date | Contents |
|---|---|---|
| **v2.0.0** (current) | 2026-12-07 | Revised manuscript (36 pp), Supplemental Material (4 pp), LaTeX source, reproduction package `reproduction-code-and-data-v2.0.0.zip` |
| v1.1.0 | 2026-12-04 | Reproduction materials `reproduction-code-and-data-v1.1.0.zip` |
| v1.0.0 | 2026-12-04 | Reproduction materials `reproduction-code-and-data-v1.0.0.zip` |

Release page: <https://github.com/Expwy9264/monitored-quantum-dynamics/releases>

## Contents

- `manuscript.pdf` — the paper (v2.0.0).
- `Supplementary-Material.pdf` — the Supplemental Material (v2.0.0).
- `source/` — LaTeX source (`manuscript.tex`, section files, `app-proofs.tex`,
  `references.bib`, `supplement.tex`) and the four vector figures.
- `reproduction/` — Python scripts, CSV data, figure PDFs, and run instructions. The same
  directory is archived in the v2.0.0 release as `reproduction-code-and-data-v2.0.0.zip`.

## What the paper does

The paper asks how much mean probe energy is needed to certify a fault in a monitored quantum
device, and what error exponent an adaptive quantum strategy can achieve when the energy budget
must hold at every call, separately under every hypothesis.

For memoryless monitored quantum instruments on a fixed finite-dimensional input support, with
trace-matched branches and exact branch readout by energy-optimal frontier probes, the paper
proves that a controlled classical experiment has the same minimum Bayes error as arbitrary
adaptive quantum strategies at every finite horizon (Theorem 2.1). For finitely many
common-support fault laws it determines the scalar Bayes error exponent (Theorems 2.2–2.3); the
exponent jumps at zero budget exactly when the ground-state opportunity probability is positive
and strictly below its peak value. A thermal-qubit collision realizes the criterion. Separately,
for a fixed-gain bosonic amplifier, the paper computes the exact conditional vacuum frontier and
two-sided joint bounds for dark records (Theorem 4.1), proves their stability under a positive
vacuum-fidelity floor (Theorem 4.2), and gives the exact finite-horizon linear program and
exponent for the one-count erasure experiment (Theorems 5.2–5.3).

The reduction is an instrument-level extension of the exact reduction of Huang, Lami, and Wilde
(PRX Quantum **5**, 020354 (2024), Eqs. (8)–(10)); the simultaneous-budget principle is that of
Hsu and Wang (IEEE Trans. Inf. Theory **71**, 6546 (2025), Thm. 2). The paper states these
relations explicitly and claims only the new elements.

## Reproduction

Requirements: Python 3 with NumPy, SciPy, and Matplotlib. The scripts are deterministic.

```bash
cd reproduction
python audit-count-compression.py
python budget_comparison.py
python instrument_rates.py
python reproduce.py
python positive_background.py --output positive_background_results.csv
python generate_positive_figure.py
```

See `reproduction/RUN-INSTRUCTIONS.md` for versions, runtimes, and the expected CSV hashes. The
CSV files contain theoretical outputs, not experimental data.

## Data availability

No experimental data were used. The numerical code and data are archived in the GitHub release
[v2.0.0](https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v2.0.0) as
`reproduction-code-and-data-v2.0.0.zip`.

## Citation

If you use this material, please cite the paper:

> Yue Wang, *Energy-constrained certification of monitored quantum dynamics*, v2.0.0 (2026),
> GitHub: Expwy9264/monitored-quantum-dynamics.

## Note on AI use

The AI-use disclosure is in the manuscript (Sec. 6, "AI use disclosure"). The original draft used
OpenAI Codex assistance; the v2.0.0 revision used a DeepSeek-based coding agent for independent
re-derivation, proof auditing, literature verification, numerical reproduction, and LaTeX editing.
The author is responsible for the manuscript and its conclusions.
