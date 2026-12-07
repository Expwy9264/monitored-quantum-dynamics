# RUN INSTRUCTIONS — reproduction package v2.0.0 (released 2026-12-07)

This directory is based on `reproduction-code-and-data-v1.1.0.zip` (the README
shipped in the archive is preserved as `README-reproduction.txt`) and is released
as `reproduction-code-and-data-v2.0.0.zip`. Three documentation/checking fixes
were applied after the numerical audit; they do not change any numerical output:

1. `instrument_rates.py`: the docstring now refers to Figure 1 (the collision
   figure in the manuscript), not the stale "Figure 4".
2. `positive_background.py`: the saturation diagnostic now prints the vacuum
   exponent at 9 digits and prints "not binding" instead of clipping a negative
   budget to 0.000000.
3. `reproduce.py`: `threshold_policy` now asserts the alternative-hypothesis
   budget as well as the null budget (the plotted curves were already feasible;
   the assertion was one-sided).

Running the commands below regenerates every CSV and every figure used in the
manuscript. The scripts are read-only with respect to the manuscript sources.

## 1. Requirements

| Component | Version used for the audit |
|---|---|
| Python | 3.12.10 (CPython, MSC v.1943, 64-bit, Windows 11) |
| numpy | 2.5.5 |
| scipy | 1.18.1 |
| matplotlib | 3.11.2 |
| pandas | 2.3.3 (only used by the audit, not by the shipped scripts) |

No LaTeX installation is needed: the four figure PDFs are produced by
Matplotlib directly.

## 2. Commands

Run from **this** directory (the scripts resolve their outputs relative to
`__file__`, so the working directory does not actually matter, but the CSV
written by `positive_background.py` and read by
`generate_positive_figure.py` must live here):

```bash
python audit-count-compression.py
python budget_comparison.py
python instrument_rates.py
python reproduce.py
python positive_background.py --output positive_background_results.csv
python generate_positive_figure.py
```

Windows PowerShell equivalent (what was actually executed):

```powershell
cd "...\PRX-Quantum-v2.0.0\Final-Revision\reproducibility"
python audit-count-compression.py
python budget_comparison.py
python instrument_rates.py
python reproduce.py
python positive_background.py --output positive_background_results.csv
python generate_positive_figure.py
```

## 3. Determinism and seeds

* **No random numbers are used anywhere in the package.** There is no
  `numpy.random`, `random`, `default_rng`, or stochastic optimizer call in the
  six scripts. Every number is a deterministic function of the parameters.
  Consequently there is **no seed to set**; `random.seed`/`np.random.seed` are
  not needed and adding them would change nothing.
* The only sources of run-to-run variation are:
  1. the `/CreationDate` field that Matplotlib embeds in each PDF
     (≠ 1 s resolution), and
  2. floating-point reduction order in BLAS/LAPACK-backed SciPy routines.
     HiGHS solves the LPs deterministically in practice; the CSV outputs were
     byte-identical between the shipped copy and the re-run.
* For bit-reproducible output on other machines, set
  `PYTHONHASHSEED=0`, `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`,
  `MKL_NUM_THREADS=1` before running. (Not required here; recorded for
  completeness.)

## 4. Runtime (measured, single warm run, Windows 11, Python 3.12.10)

| Script | Wall time | Exit | Output |
|---|---:|---:|---|
| `audit-count-compression.py` | 2.163 s | 0 | stdout only |
| `budget_comparison.py` | 0.112 s | 0 | stdout only |
| `instrument_rates.py` | 6.527 s | 0 | `instrument-rates.csv`, `instrument-rates.pdf` |
| `reproduce.py` | 6.237 s | 0 | `frontiers.pdf`, `exponents.pdf` |
| `positive_background.py --output positive_background_results.csv` | 7.483 s | 0 | `positive_background_results.csv` |
| `generate_positive_figure.py` | 2.210 s | 0 | `positive-background-figure.pdf` |
| **total** | **24.73 s** | | |

No warnings or errors were emitted on stdout/stderr by any script.

## 5. Expected outputs and checksums

CSV files are deterministic (byte-stable across runs):

| File | Bytes | SHA-256 |
|---|---:|---|
| `instrument-rates.csv` | 316 644 | `E772CAB69A590BD6F55E1B7FFA680DF18044ED0E150AC04E9368D584BA3BE54B` |
| `positive_background_results.csv` | 1 868 | `F0F76076A16912D1137D6D68361E79E65675562F52E09A3D2AA857779FD191D2` |

Figure PDFs differ from run to run only in the embedded `/CreationDate`.
The hashes below are over the PDF bytes **with the date string masked**, so
they are stable identifiers of the figure content:

| File | Bytes | SHA-256 (date masked) | Matches LaTeX-source copy? |
|---|---:|---|---|
| `frontiers.pdf` | 24 838 | `ea3ef8ef5149f5f424cf3483c9264875b398d32be23d58c8e1e646533c7a2a9d` | yes (byte-identical except date) |
| `exponents.pdf` | 39 067 | `fe95240447be089f629dc596cc3d5d538430f904170f235beed39c9575e23ba3` | yes |
| `instrument-rates.pdf` | 24 799 | `f1233fd33b580717ac035434b8c04d2623e168f9b0f46451e477fdd12a37ca8c` | yes |
| `positive-background-figure.pdf` | 18 219 | `fcd77b1bbc86be9109b9fd72a131311d4ced40fff839159f051e295d673a2bd0` | yes |

## 6. Quick self-check

After the run, these should hold (they are the package's own assertions):

* `audit-count-compression.py` prints `full == counts` to 12 decimals at 2/4/5
  calls and all per-hypothesis spends are ≤ 0.18.
* `budget_comparison.py` prints roundwise `0.07033559448882` and total-budget
  `0.08518159226353`.
* `instrument_rates.py` prints a warm-bath jump `0.006304383 → 0.017517565`
  and a cold-bath slope `0.108942511`.
* `reproduce.py` prints `Verified vacuum frontiers and exact two-call averaged
  optima.` and threshold rates `0.163888 / 0.160805`.
* `positive_background.py` prints `adaptive=0.012452950`,
  `independent=0.008232719`, `Vacuum exponent: 0.007764902`, a "not binding"
  saturation message for the default parameter set, and
  `LP=0.3465811146847281` at 10 calls.
* `generate_positive_figure.py` prints nothing and exits 0.

A fuller independent verification (Decimal recomputation, exact rational
physics, LP audit, CSV and figure audits) lives one level up in
`..\Numerics-Audit\`; see `..\Numerics-Reproduction-Report.md`.
