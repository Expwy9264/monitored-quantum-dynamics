# monitored-quantum-dynamics

**Energy-constrained certification of monitored quantum dynamics**
Yue Wang, Sichuan University

This repository contains the manuscript, the Supplemental Material, the LaTeX source, and the
reproduction package for the paper. The current version is **v3.0.0**, the PRX Quantum revision
(7 December 2026).

## Versions

| Version | Date | Contents |
|---|---|---|
| **v3.0.0** (current) | 2026-12-07 | PRX Quantum revision: manuscript (43 pp with appendices), Supplemental Material (5 pp), LaTeX source, reproduction package `reproduction-code-and-data-v3.0.0.zip` |
| v2.0.0 | 2026-12-07 | Previous revision: manuscript, Supplemental Material, source, reproduction package `reproduction-code-and-data-v2.0.0.zip` |
| v1.1.0 | 2026-12-04 | Reproduction materials `reproduction-code-and-data-v1.1.0.zip` |
| v1.0.0 | 2026-12-04 | Reproduction materials `reproduction-code-and-data-v1.0.0.zip` |

Release page: <https://github.com/Expwy9264/monitored-quantum-dynamics/releases>

## Contents

- `PRXQuantum-Manuscript.pdf` — the paper (v3.0.0).
- `Supplementary-Material.pdf` — the Supplemental Material (v3.0.0), including the finite-sample
  LP, numerical specification, and verification records.
- `source/` — self-contained LaTeX source (`PRXQuantum-Manuscript.tex`, `References.bib`,
  `figures/`).
- `reproduction/` — Python scripts, CSV data, figure PDFs, and run instructions. The same directory
  is archived in the v3.0.0 release as `reproduction-code-and-data-v3.0.0.zip`.

## What the paper does

The paper asks how much mean probe energy is needed to certify a fault in a monitored quantum
device, and what error exponent an adaptive quantum strategy can achieve when the energy budget
must hold at every call, separately under every hypothesis.

For memoryless monitored quantum instruments on a finite-dimensional input support, with
trace-matched branches and exact branch readout by energy-optimal frontier probes, the paper
proves an exact classical reduction: at every finite horizon, the optimal Bayes risk of arbitrary
adaptive quantum strategies equals that of a controlled classical experiment with opportunity
curve \(g(e)\) (Theorem 2.1). For two common-support fault laws the optimal Bayes error exponent is
exactly the minimum of two directional exponents, and it jumps at zero budget exactly when
\(0<g(0)<g(B)\) (Theorem 2.2). For finitely many laws one policy meets every hypothesis-specific
budget and attains the minimum pairwise exponent (Theorem 2.3). A separate part analyzes a
fixed-gain bosonic amplifier: the conditional dark-record frontier is exact, the joint frontier is
a two-sided bound, and the one-count erasure model has an exact finite-horizon linear program and
averaged-budget exponent (Theorems 4.1–4.2 and 5.1–5.3).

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
[v3.0.0](https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.0) as
`reproduction-code-and-data-v3.0.0.zip`.

## Citation

If you use this material, please cite the paper:

> Yue Wang, *Energy-constrained certification of monitored quantum dynamics*, v3.0.0 (2026),
> GitHub: Expwy9264/monitored-quantum-dynamics.

## Note on AI use

The AI-use disclosure is in the manuscript (Sec. 6, “AI Use Disclosure”). The original draft used
OpenAI Codex assistance; the v2.0.0/v3.0.0 revision used a DeepSeek-based coding agent for
independent re-derivation, proof auditing, literature verification, numerical reproduction, and
LaTeX editing. The author is responsible for the manuscript and its conclusions.
