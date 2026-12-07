# Reproduction Instructions — v3.0.2

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.2 (final submission revision of v3.0.1)
**Date:** 7 December 2026

This package contains the code and data for Figures 1–4, the finite LP checks, and the numerical
values quoted in the paper. The numbers are theoretical outputs, not experimental data.

---

## 1. Directory layout

```
PRXQuantum-Submission-Final/
├── reproduction-code/          # six scripts, run instructions, supplement PDF
├── numerical-data/             # CSVs, four figure PDFs, Figure 4 LP points, supplement
├── PRXQuantum-Manuscript.pdf
├── manuscript.tex
├── references.bib
├── Supplemental-Material.pdf
└── reproduction-instructions.md
```

The release archive is `reproduction-code-and-data-v3.0.2.zip`, SHA-256

```
EDE19D369B63657C0C96925EC3E13F9185B55BC11DAB5198BC2C4CED0EC1FAC8
```

The archive keeps the legacy filename `Supplementary-Material.pdf` for the same 5-page supplement
that is delivered as `Supplemental-Material.pdf` at the top level.

---

## 2. Requirements

| Component | Version used |
|---|---|
| Python | 3.12.10 (CPython, 64-bit, Windows 11) |
| numpy | 2.5.5 |
| scipy | 1.18.1 |
| matplotlib | 3.11.2 |

No LaTeX installation is needed for the numerical scripts; the four figure PDFs are produced by
Matplotlib.

---

## 3. Commands

Run from `reproduction-code/`:

```powershell
python audit-count-compression.py
python budget_comparison.py
python instrument_rates.py
python reproduce.py
python positive_background.py --output positive_background_results.csv
python generate_positive_figure.py
```

The scripts write their CSV/PDF outputs to the current directory. Compare them with the archived
copies in `numerical-data/`.

---

## 4. Expected checks

### 4.1 CSV hashes

| File | SHA-256 |
|---|---|
| `instrument-rates.csv` | `E772CAB69A590BD6F55E1B7FFA680DF18044ED0E150AC04E9368D584BA3BE54B` |
| `positive_background_results.csv` | `F0F76076A16912D1137D6D68361E79E65675562F52E09A3D2AA857779FD191D2` |

These hashes are unchanged from v1.1.0/v2.0.0/v3.0.0/v3.0.1.

### 4.2 Eq. (12) boundary checks

`instrument_rates.py` asserts:

```python
assert math.isclose(opportunity(0, 0.5), ETA / 2)
assert math.isclose(opportunity(1, 0.5), ETA / 2)
assert math.isclose(opportunity(0, 0), 0.0)
assert math.isclose(opportunity(1, 0), ETA)
assert math.isclose(opportunity(0, 0.20), ETA * 0.20)
assert math.isclose(opportunity(1, 0.20), ETA * 0.80)
```

This checks the factor \(\eta\) on both terms of
\(F=\eta[r\ket0\bra0+(1-r)\ket1\bra1]\) and the boundaries \(r=0,1/2\).

### 4.3 Figure 4 three LP optima

| Calls | Optimal Bayes risk |
|---:|---:|
| 5 | `0.4083796698890241` |
| 10 | `0.3465811146847281` |
| 20 | `0.2774406243974477` |

These are the three markers in Figure 4. The values are also in
`numerical-data/figure4-lp-points.csv`.

To recompute them independently:

```python
import positive_background as pb
m = pb.Model(0.8, 0.10, 0.35, 0.10)
print([pb.exact_finite_lp(m, M) for M in (5, 10, 20)])
```

---

## 5. Determinism

No random numbers are used. The CSV outputs are byte-stable. The figure PDFs differ from run to
run only in the embedded `/CreationDate`; the plotted content is identical.

---

## 6. What changed in v3.0.2

The formulas and all numerical values are unchanged. The revision adds:

- an explicit derivation of the factor \(\eta\) in Eq. (12);
- an explicit normalization derivation of the conditional amplitude \(H/(s\sqrt L)\) in
  Theorem 4.2;
- the \(m+1\) truncation sentence;
- boundary assertions in `instrument_rates.py`;
- the v3.0.2 URLs.

The v3.0.1 Appendix H repair (\(V=M^{3/4}\) split, Hellinger low-variance, Berry–Esseen
high-variance) is preserved.

---

## 7. Release

- Repository: <https://github.com/Expwy9264/monitored-quantum-dynamics>
- Release v3.0.2: <https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.2>
- Asset: `reproduction-code-and-data-v3.0.2.zip`
- v3.0.0 and v3.0.1 are historical releases; use v3.0.2 for the final submission.
