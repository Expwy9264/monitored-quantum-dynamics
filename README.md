# monitored-quantum-dynamics — v3.0.1

**Paper:** *Energy-constrained certification of monitored quantum dynamics*
**Author:** Yue Wang, Sichuan University
**ORCID:** [0009-0003-9619-2827](https://orcid.org/0009-0003-9619-2827)
**Current version:** v3.0.1 (final mathematical repair of v3.0.0)
**Date:** 7 December 2026

This repository contains the manuscript, Supplemental Material, LaTeX source, mathematical audit,
and reproduction package for the paper.

## Versions

| Version | Date | Contents |
|---|---|---|
| **v3.0.1** (current) | 2026-12-07 | Final repair of Appendix H, Lemma H.1; 43-page manuscript; 5-page supplement; source; audit; reproduction |
| v3.0.0 | 2026-12-07 | PRX Quantum revision; contains the pre-repair Appendix H, Lemma H.1 — use v3.0.1 instead |
| v2.0.0 | 2026-12-07 | Previous revision |
| v1.1.0 | 2026-12-04 | Reproduction materials |
| v1.0.0 | 2026-12-04 | Reproduction materials |

Release page: <https://github.com/Expwy9264/monitored-quantum-dynamics/releases>

## Contents

- `PRXQuantum-Manuscript.pdf` — the paper (43 pp).
- `Supplemental-Material.pdf` — Supplemental Material (5 pp), including the finite-sample LP,
  numerical specification, and verification records.
- `manuscript.tex`, `references.bib`, `figures/`, `supplement.tex` — LaTeX source.
- `reproduction-code/` — six Python scripts and run instructions.
- `numerical-data/` — CSV data, four figure PDFs, Figure 4 LP points, and the supplement.
- `Final-Mathematical-Audit.md`, `Lemma-H1-Repair.md`, `Theorem-H1-Verification.md`,
  `Theorem-42-Verification.md`, `Final-Theorem-Verification-Matrix.md` — audit records.
- `Final-Revision-Report.md`, `Changes-Diff.md`, `P0-P3-Completion-Matrix.md` — revision records.
- `Cover-Letter.md`, `AI-Disclosure.md`, `Data-Availability.md`, `Submission-Checklist.md`,
  `Novelty-Comparison.md`, `Popular-Summary.md` — submission materials.

## What the paper does

The paper asks how much mean probe energy is needed to certify a fault in a monitored quantum
device, and what error exponent an adaptive quantum strategy can achieve when the energy budget
must hold at every call, separately under every hypothesis.

For memoryless monitored quantum instruments on a finite-dimensional input support, with
trace-matched branches and exact branch readout by energy-optimal frontier probes, the paper
proves an exact classical reduction (Theorem 2.1). For two common-support fault laws the optimal
Bayes error exponent is the minimum of two directional exponents and jumps at zero budget exactly
when \(0<g(0)<g(B)\) (Theorem 2.2). For finitely many laws one policy meets every
hypothesis-specific budget (Theorem 2.3). A separate part analyzes a fixed-gain bosonic amplifier
(Theorems 4.1–4.2) and the one-count erasure model (Theorems 5.1–5.3).

The reduction is an instrument-level extension of Huang, Lami, and Wilde [*PRX Quantum* **5**,
020354 (2024), Eqs. (8)–(10)]; the simultaneous-budget principle is that of Hsu and Wang [*IEEE
Trans. Inf. Theory* **71**, 6546 (2025), Thm. 2]. The paper states these relations explicitly and
claims only the new elements.

## The v3.0.1 correction

The v3.0.0 Lemma H.1 proof split at \(V=M^{4/3}\) and inferred
\(\sum_t f(e_t)=o(M)\) from \(V<M^{4/3}\). This is false because \(M^{4/3}/M\to\infty\).
v3.0.1 splits at \(V=M^{3/4}\):

- \(V<M^{3/4}\): \(\sum_t f(e_t)<c_2M^{3/4}=o(M)\); a Hellinger-affinity bound gives
  \(R_M\ge\frac12e^{-2\sum_t f(e_t)}=e^{-\sum_t f(e_t)-o(M)}\).
- \(V\ge M^{3/4}\): Berry–Esseen error \(O(M^{-1/8})\); the window
  \(\Delta_M=\sqrt{V\log M}=o(M)\) has probability at least \(1/3\); the change of measure gives
  the same bound.

Theorem H.1 is re-verified; its statement is unchanged. No theorem was weakened; no new assumption
was added.

## Reproduction

Requirements: Python 3 with NumPy, SciPy, and Matplotlib. The scripts are deterministic.

```bash
cd reproduction-code
python audit-count-compression.py
python budget_comparison.py
python instrument_rates.py
python reproduce.py
python positive_background.py --output positive_background_results.csv
python generate_positive_figure.py
```

See `reproduction-instructions.md` for versions, hashes, and the Figure 4 LP points. The CSV files
contain theoretical outputs, not experimental data.

## Data availability

No experimental data were used. The numerical code and data are archived in the GitHub release
[v3.0.1](https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1) as
`reproduction-code-and-data-v3.0.1.zip` (SHA-256
`105C7286AA28FD92CFA0F7AE07A79B6FE3F2F5D7FE955294F4E2D81A87597CB8`).

## Citation

> Yue Wang, *Energy-constrained certification of monitored quantum dynamics*, v3.0.1 (2026),
> GitHub: Expwy9264/monitored-quantum-dynamics.

## AI use

OpenAI Codex was used only in the original v1.1.0 stage. The v2.0.0/v3.0.0 revisions and the
v3.0.1 final repair were performed with DeepSeek Harness (DeepSeek Flash model; exact build not
recorded). The author is responsible for the final text and conclusions. See `AI-Disclosure.md`.
