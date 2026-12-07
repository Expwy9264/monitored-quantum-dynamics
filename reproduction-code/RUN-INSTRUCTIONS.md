# RUN INSTRUCTIONS — reproduction package v3.0.2 (PRX Quantum final submission)

This directory is based on `reproduction-code-and-data-v1.1.0.zip` and is released as
`reproduction-code-and-data-v3.0.2.zip` with the final PRX Quantum submission of the paper. The
numerical results are unchanged from v1.1.0/v2.0.0/v3.0.0/v3.0.1. Three checking/documentation
fixes were applied after the earlier numerical audit:

1. `instrument_rates.py`: the docstring refers to Figure 1 (the collision figure).
2. `positive_background.py`: prints the vacuum exponent at 9 digits and reports a non-binding
   saturation instead of clipping a negative value to 0.000000.
3. `reproduce.py`: `threshold_policy` asserts the alternative-hypothesis budget as well as the
   null budget.

## 1. Requirements

| Component | Version used for the audit |
|---|---|
| Python | 3.12.10 (CPython, MSC v.1943, 64-bit, Windows 11) |
| numpy | 2.5.5 |
| scipy | 1.18.1 |
| matplotlib | 3.11.2 |
| pandas | 2.3.3 (only used by the audit, not by the shipped scripts) |

No LaTeX installation is needed: the four figure PDFs are produced by Matplotlib directly.

## 2. Commands

Run from this directory:

```powershell
python audit-count-compression.py
python budget_comparison.py
python instrument_rates.py
python reproduce.py
python positive_background.py --output positive_background_results.csv
python generate_positive_figure.py
```

## 3. Determinism and seeds

No random numbers are used in the package. Every number is a deterministic function of the
parameters. The only run-to-run variation is the `/CreationDate` field that Matplotlib embeds in
each PDF; the CSV outputs are byte-stable.

## 4. Runtime (measured, single warm run)

| Script | Wall time | Exit | Output |
|---|---:|---:|---|
| `audit-count-compression.py` | 2.163 s | 0 | stdout only |
| `budget_comparison.py` | 0.112 s | 0 | stdout only |
| `instrument_rates.py` | 6.527 s | 0 | `instrument-rates.csv`, `instrument-rates.pdf` |
| `reproduce.py` | 6.237 s | 0 | `frontiers.pdf`, `exponents.pdf` |
| `positive_background.py --output positive_background_results.csv` | 7.483 s | 0 | `positive_background_results.csv` |
| `generate_positive_figure.py` | 2.210 s | 0 | `positive-background-figure.pdf` |
| **total** | **24.73 s** | | |

## 5. Expected outputs and checksums

| File | Bytes | SHA-256 |
|---|---:|---|
| `instrument-rates.csv` | 316 644 | `E772CAB69A590BD6F55E1B7FFA680DF18044ED0E150AC04E9368D584BA3BE54B` |
| `positive_background_results.csv` | 1 868 | `F0F76076A16912D1137D6D68361E79E65675562F52E09A3D2AA857779FD191D2` |

The figure PDFs differ from run to run only in the embedded `/CreationDate`. The numerical values
are theoretical outputs, not experimental data.

## 6. Quick self-check

* `audit-count-compression.py` prints `full == counts` to 12 decimals at 2/4/5 calls and all
  per-hypothesis spends are ≤ 0.18.
* `budget_comparison.py` prints roundwise `0.07033559448882` and total-budget
  `0.08518159226353`.
* `instrument_rates.py` prints a warm-bath jump `0.006304383 → 0.017517565` and a cold-bath slope
  `0.108942511`.
* `reproduce.py` prints `Verified vacuum frontiers and exact two-call averaged optima.` and
  threshold rates `0.163888 / 0.160805`.
* `positive_background.py` prints `adaptive=0.012452950`, `independent=0.008232719`,
  `Vacuum exponent: 0.007764902`, a "not binding" saturation message for the default parameter
  set, and `LP=0.3465811146847281` at 10 calls.
* `generate_positive_figure.py` prints nothing and exits 0.

The PRX Quantum revision adds the verification records in
`Supplementary-Material.pdf`; the numerical content of the supplement is unchanged. Version 3.0.1
repairs the proof of Lemma H.1 in Appendix H (the \(V<M^{4/3}\) low-variance inference in v3.0.0
was invalid; the final proof uses \(V<M^{3/4}\) and a Hellinger-affinity argument). The scripts and
CSV values are unchanged.

Version 3.0.2 adds the explicit Eq. (12) derivation and Theorem 4.2 conditional-amplitude
derivation, and boundary assertions in `instrument_rates.py`. The formulas and all numerical
values are unchanged.
