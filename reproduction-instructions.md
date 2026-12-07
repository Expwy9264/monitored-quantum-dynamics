# Reproduction Instructions — v3.0.1

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.1 (final mathematical repair of v3.0.0)
**Date:** 7 December 2026

This package contains the code and data for Figures 1–4, the finite LP checks, and the numerical
values quoted in the paper. The numbers are theoretical outputs, not experimental data.

---

## 1. Directory layout

```
PRXQuantum-Final/
├── reproduction-code/          # six scripts, run instructions, supplement PDF
├── numerical-data/             # CSVs, four figure PDFs, Figure 4 LP points, supplement
├── PRXQuantum-Manuscript.pdf
├── manuscript.tex
├── references.bib
├── Supplemental-Material.pdf
└── reproduction-instructions.md
```

The release archive is `reproduction-code-and-data-v3.0.1.zip`, SHA-256

```
105C7286AA28FD92CFA0F7AE07A79B6FE3F2F5D7FE955294F4E2D81A87597CB8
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

These hashes are unchanged from v1.1.0/v2.0.0/v3.0.0.

### 4.2 Headline numbers

- Roundwise / total-budget exponents: `0.07033559448882` / `0.08518159226353`.
- One-count adaptive / independent / vacuum: `0.012452950` / `0.008232719` / `0.007764902`.
- Threshold rates at 3000 uses: `0.163888` (E=0.04), `0.160805` (E=0.0025).
- `positive_background.py` at 10 calls: LP `0.3465811146847281`; at 20 calls:
  `0.2774406243974477`.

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

## 6. What changed in v3.0.1

The numerical results are unchanged. The only mathematical change is the Appendix H, Lemma H.1
proof repair:

- v3.0.0 split at \(V=M^{4/3}\) and incorrectly inferred \(\sum_t f(e_t)=o(M)\) in the
  low-variance case;
- v3.0.1 splits at \(V=M^{3/4}\), uses a Hellinger-affinity bound for \(V<M^{3/4}\), and
  Berry–Esseen with error \(M^{-1/8}\) for \(V\ge M^{3/4}\).

The scripts, CSV values, and figures are unaffected. The Supplemental Material records the repair.

---

## 7. Release

- Repository: <https://github.com/Expwy9264/monitored-quantum-dynamics>
- Release v3.0.1: <https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1>
- Asset: `reproduction-code-and-data-v3.0.1.zip`
- The v3.0.0 release is retained as a historical release; it contains the pre-repair Appendix H.
  Use v3.0.1 for the final reproduction.
