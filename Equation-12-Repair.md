# Equation (12) Repair — Thermal-Qubit Opportunity Effect

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.2 (final submission revision of v3.0.1)
**Date:** 7 December 2026
**Location:** Section 2.4, Eq. (12), `sec-general.tex`
**Status:** **VERIFIED** (the current 43-page baseline already has the correct formula; an explicit
derivation is added, no formula change is needed)

---

## 1. The reported inconsistency

The review report quotes

\[
F=\eta r\ket0\bra0+(1-r)\ket1\bra1,
\qquad
g(e)=\eta[r+(1-2r)e].
\tag{12-reported}
\]

These two expressions are inconsistent: the first has \(\eta\) only on the ground-state term,
while the second has \(\eta\) on both the ground and excited contributions.

The corrected form is

\[
F=\eta r\ket0\bra0+\eta(1-r)\ket1\bra1
=\eta\bigl[r\ket0\bra0+(1-r)\ket1\bra1\bigr],
\qquad
g(e)=\eta[r+(1-2r)e].
\tag{12-correct}
\]

**The current 43-page baseline already has (12-correct).** The source line in
`PRXQuantum-Final/manuscript/sec-general.tex` is

```latex
F=\eta\big[r\ket0\bra0+(1-r)\ket1\bra1\big],
\qquad g(e)=\eta[r+(1-2r)e].
```

and the v3.0.0 PDF (page 7) and v3.0.1 PDF (page 7) both typeset the factor \(\eta\) outside the
bracket. The form (12-reported) is **not present** in the current baseline. If a review copy shows
(12-reported), that copy is stale or has a transcription error; the correction is exactly the
placement of \(\eta\) on both terms, which the current source already has.

---

## 2. Independent derivation from the partial swap

### 2.1 The interaction

The signal qubit has Hamiltonian \(H=\ket1\bra1\). A fresh bath qubit is prepared in

\[
\rho_B=(1-r)\ket0\bra0+r\ket1\bra1,
\qquad 0\le r\le\frac12.
\]

The excitation-preserving partial swap is

\[
U_\vartheta=\cos\vartheta\,I-i\sin\vartheta\,\mathrm{SWAP},
\qquad
\eta=\sin^2\vartheta.
\]

The relevant transition amplitudes are

\[
\begin{aligned}
\ket{0_S1_B}&\longmapsto
\cos\vartheta\ket{0_S1_B}-i\sin\vartheta\ket{1_S0_B},\\
\ket{1_S0_B}&\longmapsto
\cos\vartheta\ket{1_S0_B}-i\sin\vartheta\ket{0_S1_B}.
\end{aligned}
\]

A change of bath occupation occurs with probability \(\eta\) in each case.

### 2.2 Flag probabilities

- **Flag \(1\to0\).** The bath must start in \(\ket1\) (probability \(r\)) and the swap must
  succeed (probability \(\eta\)). The flag probability is \(\eta r\). On this flag the signal
  input was in its ground-state component, so the input effect is \(\ket0\bra0\).
- **Flag \(0\to1\).** The bath must start in \(\ket0\) (probability \(1-r\)) and the swap must
  succeed (probability \(\eta\)). The flag probability is \(\eta(1-r)\). On this flag the signal
  input was in its excited component, so the input effect is \(\ket1\bra1\).

The opportunity effect is the sum of the flag effects:

\[
F=\eta r\ket0\bra0+\eta(1-r)\ket1\bra1
=\eta\bigl[r\ket0\bra0+(1-r)\ket1\bra1\bigr].
\tag{12}
\]

The factor \(\eta\) multiplies **both** terms. The two flag probabilities are \(\eta r\) and
\(\eta(1-r)\), not \(\eta r\) and \(1-r\). This is the source of the reported inconsistency.

### 2.3 Opportunity curve

For a signal input with excitation probability \(e\),

\[
\rho_e=(1-e)\ket0\bra0+e\ket1\bra1,
\]

so

\[
g(e)=\Tr(F\rho_e)
=\eta r(1-e)+\eta(1-r)e
=\eta[r+(1-2r)e].
\tag{13}
\]

Equations (12) and (13) are now manifestly consistent.

---

## 3. Boundary checks

| Case | \(F\) | \(g(0)\) | \(g(1)\) | Jump? |
|---|---|---|---|---|
| \(r=0\) (cold bath) | \(\eta\ket1\bra1\) | \(0\) | \(\eta\) | No: \(g(0)=0\) |
| \(0<r<1/2\) | \(\eta[r\ket0\bra0+(1-r)\ket1\bra1]\) | \(\eta r\) | \(\eta(1-r)\) | Yes: \(0<g(0)<g(1)\) |
| \(r=1/2\) (maximally mixed bath) | \((\eta/2)I\) | \(\eta/2\) | \(\eta/2\) | No: \(g(0)=g(1)\) |

At \(r=1/2\),

\[
g(0)=g(1)=\frac{\eta}{2},
\]

as required.

At \(r=0\), \(g(e)=\eta e\); the low-energy law is
\(\gamma(E)=\eta E\min_iD_i+O(E^2)\), matching the text.

---

## 4. Downstream checks

### 4.1 Theorem 2.2

The jump criterion is

\[
0<g(0)<g(B).
\]

In the thermal model \(B=1\), \(g(0)=\eta r\), and \(g(1)=\eta(1-r)\). The criterion becomes
\(0<r<1/2\), exactly as stated in the paper. At \(r=0\) and \(r=1/2\) there is no jump. The exact
binary exponent formula and the low-energy expansion are unaffected.

### 4.2 Figure 1

The Python implementation in `instrument_rates.py` uses

```python
def opportunity(energy, bath_excitation):
    return ETA * (bath_excitation + (1 - 2 * bath_excitation) * energy)
```

which is exactly (13) with \(\eta=\) `ETA`. The figure parameters are
\(\eta=0.65\), \(p_0=0.10\), \(p_1=0.35\), and bath excitations \(r=0\) and \(r=0.20\), matching
the caption. After the repair we added boundary assertions for
\(r=0,0.20,0.5\) and \(e=0,1\):

```python
assert math.isclose(opportunity(0, 0.5), ETA / 2)
assert math.isclose(opportunity(1, 0.5), ETA / 2)
assert math.isclose(opportunity(0, 0), 0.0)
assert math.isclose(opportunity(1, 0), ETA)
assert math.isclose(opportunity(0, 0.20), ETA * 0.20)
assert math.isclose(opportunity(1, 0.20), ETA * 0.80)
```

All pass. Figure 1 was regenerated. The CSV hash is unchanged:
`E772CAB69A590BD6F55E1B7FFA680DF18044ED0E150AC04E9368D584BA3BE54B`.

### 4.3 Other references

A search of the LaTeX sources found no other occurrence of the reported form
\(\eta r\ket0\bra0+(1-r)\ket1\bra1\). The only occurrence is the correct factored form (12).

---

## 5. What was changed in the LaTeX

The equation itself was **already correct**. To make the derivation auditable and to address the
review directly, the following explanatory text was added before Eq. (12):

> To derive the opportunity effect, condition on the bath initial state. The flag \(1\to0\)
> requires an initially excited bath and a successful swap, hence has probability \(\eta r\); on
> this flag the signal input is projected onto \(\ket0\bra0\). The flag \(0\to1\) requires an
> initially ground bath and a successful swap, hence has probability \(\eta(1-r)\); on this flag
> the signal input is projected onto \(\ket1\bra1\).

and after Eq. (12):

> The factor \(\eta\) multiplies both terms: the flag probabilities are \(\eta r\) and
> \(\eta(1-r)\), not \(\eta r\) and \(1-r\). In particular \(g(0)=\eta r\),
> \(g(1)=\eta(1-r)\), and \(g(0)=g(1)=\eta/2\) at \(r=1/2\).

No coefficient, theorem, or numerical value was changed.

---

## 6. Verdict

- (12-reported) is wrong and is not in the current baseline.
- (12-correct) is correct, is already in the baseline, and is now derived explicitly in the LaTeX.
- Eq. (13) is consistent with Eq. (12).
- \(r=0\), \(r=1/2\), and \(0<r<1/2\) behave correctly.
- Theorem 2.2, Figure 1, the CSV, and the caption are consistent.

**Status: VERIFIED.**
