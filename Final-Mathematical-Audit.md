# Final Mathematical Audit — v3.0.2

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.2 (final submission revision of v3.0.1)
**Date:** 7 December 2026
**Baseline:** v3.0.1, 43 pp, `PRXQuantum-Final/`
**Final:** 44 pp (43 pp baseline + one page of explicit derivations), `PRXQuantum-Submission-Final/`
**Auditor:** DeepSeek Harness coding agent (DeepSeek Flash model; exact build not recorded)

---

## 0. Executive summary

The review report identified two mathematical errors:

1. Eq. (12), Section 2.4: \(F=\eta r\ket0\bra0+(1-r)\ket1\bra1\), inconsistent with
   \(g(e)=\eta[r+(1-2r)e]\).
2. Theorem 4.2, Section 4.2: the conditional-amplitude bound \(H/(sL)\) instead of
   \(H/(s\sqrt L)\).

**Neither erroneous form is present in the current 43-page baseline.** Both the v3.0.0 and v3.0.1
sources/PDFs already contain the correct forms:

\[
F=\eta\bigl[r\ket0\bra0+(1-r)\ket1\bra1\bigr],
\qquad
g(e)=\eta[r+(1-2r)e],
\tag{12}
\]

and

\[
\text{conditional amplitude}\le\frac{H}{s\sqrt L},
\qquad
L=\left\lceil\left(\frac{H}{s\epsilon}\right)^2\right\rceil.
\tag{4.2}
\]

The review forms are stale or transcribed from an earlier draft. We independently re-derived both
results, checked all downstream dependencies, and added the explicit derivations to the LaTeX so
that the correctness is auditable. **No formula, theorem statement, constant, or numerical value
was changed.** The Appendix H repair from v3.0.1 is preserved.

| Item | Status |
|---|---|
| Eq. (12) and Eq. (13) | **VERIFIED** (baseline already correct; derivation added) |
| Figure 1 | **VERIFIED** (regenerated; CSV hash unchanged) |
| Theorem 4.2 conditional amplitude | **VERIFIED** (baseline already correct; derivation added) |
| Theorem 4.2 conditional/joint energy orders | **VERIFIED** |
| Lemma 4.1 / block inverse | **VERIFIED** |
| Appendix H, Lemma H.1 repair | **VERIFIED** (preserved) |
| Core theorems 2.1–2.3, 4.1, 5.1–5.3, H.1 | **VERIFIED** |
| Numerical claims | **VERIFIED** |
| Physical-device claims | **PLAUSIBLE** |
| Novelty | **PARTIALLY PRIOR** |

**No theorem was modified, weakened, or deleted. No new counterexample to a stated theorem was
found.**

---

## 1. P0-1 — Eq. (12) and the thermal-qubit opportunity effect

### 1.1 The reported form

The review quotes

\[
F_{\rm reported}=\eta r\ket0\bra0+(1-r)\ket1\bra1.
\]

With this \(F\),

\[
\Tr(F\rho_e)=\eta r(1-e)+(1-r)e
\ne\eta[r+(1-2r)e].
\]

The inconsistency is real **for that form**.

### 1.2 The baseline form

The current source (`sec-general.tex`, Eq. `eq:collision`) has

\[
F=\eta r\ket0\bra0+\eta(1-r)\ket1\bra1
=\eta\bigl[r\ket0\bra0+(1-r)\ket1\bra1\bigr].
\]

The factor \(\eta\) is outside the bracket, multiplying both terms. This is the correct form. The
v3.0.0 PDF page 7 and the v3.0.1 PDF page 7 both typeset it this way. The reported form is not in
the baseline.

### 1.3 Independent derivation

Condition on the bath initial state.

- Flag \(1\to0\): bath initially \(\ket1\) (probability \(r\)), swap succeeds (probability
  \(\eta\)). Flag probability \(\eta r\); signal input effect \(\ket0\bra0\).
- Flag \(0\to1\): bath initially \(\ket0\) (probability \(1-r\)), swap succeeds (probability
  \(\eta\)). Flag probability \(\eta(1-r)\); signal input effect \(\ket1\bra1\).

Hence

\[
F=\eta r\ket0\bra0+\eta(1-r)\ket1\bra1
=\eta\bigl[r\ket0\bra0+(1-r)\ket1\bra1\bigr].
\]

For input excitation \(e\),

\[
g(e)=\Tr(F\rho_e)
=\eta[r(1-e)+(1-r)e]
=\eta[r+(1-2r)e].
\]

### 1.4 Boundary checks

- \(r=0\): \(F=\eta\ket1\bra1\), \(g(0)=0\), \(g(1)=\eta\), \(g(e)=\eta e\). No jump.
- \(0<r<1/2\): \(g(0)=\eta r<g(1)=\eta(1-r)\). Jump.
- \(r=1/2\): \(F=(\eta/2)I\), \(g(0)=g(1)=\eta/2\). No jump.

### 1.5 Downstream

- Theorem 2.2's jump criterion \(0<g(0)<g(B)\) becomes \(0<r<1/2\); the paper states this.
- The low-energy law at \(r=0\) is \(\gamma(E)=\eta E\min_iD_i+O(E^2)\); unaffected.
- Figure 1 uses the correct `opportunity` function; the code now asserts the \(r=0,0.2,0.5\) and
  \(e=0,1\) boundaries. The CSV hash is unchanged.
- A source search found no occurrence of the reported form.

### 1.6 Status

**VERIFIED.** The baseline was already correct; the final LaTeX adds the explicit derivation. No
coefficient changed. See `Equation-12-Repair.md`.

---

## 2. P0-2 — Theorem 4.2 conditional-amplitude bound

### 2.1 The reported form

The review quotes

\[
\frac{H}{sL}.
\]

For \(y=L^{-1/2}\sum_{k<L}\ket k\), \(|\langle k|y\rangle|=L^{-1/2}\), not \(L^{-1}\). The
reported form is therefore wrong.

### 2.2 The baseline form

The current source (`sec-dark.tex`, proof of Theorem 4.2) has

\[
\text{conditional amplitude}\le\frac{H}{s\sqrt L},
\qquad
L=\left\lceil\left(\frac{H}{s\epsilon}\right)^2\right\rceil.
\]

The reported \(H/(sL)\) is not in the baseline. The v3.0.0 and v3.0.1 PDFs both typeset
\(H/(s\sqrt L)\).

### 2.3 Independent derivation

\[
y=L^{-1/2}\sum_{k<L}\ket k,
\qquad
\|y\|=1,
\qquad
|\langle k|y\rangle|=L^{-1/2}.
\]

Let \(v=(B_\psi^\dagger)^{-1}y\), \(\phi=v/\|v\|\). Then

\[
1=\|y\|=\|B_\psi^\dagger v\|\le H\|v\|
\Longrightarrow
\|v\|\ge\frac1H.
\]

For \(0\le k<L\),

\[
|\langle\phi|B_\psi|k\rangle|
=\frac{|\langle k|y\rangle|}{\|v\|}
\le\frac{H}{\sqrt L}.
\]

Dividing by \(\|B_\psi\ket k\|\ge s\),

\[
\frac{|\langle\phi|B_\psi|k\rangle|}{\|B_\psi\ket k\|}
\le\frac{H}{s\sqrt L}.
\]

With \(L=\lceil(H/(s\epsilon))^2\rceil\), this is at most \(\epsilon\). If \(L>m+1\), truncate at
\(m+1\); the energy is at most \(m+1\), the other branch of the minimum.

### 2.4 Conditional energy

- Upper: \(L=O(\epsilon^{-2})\) and \(m+1\); hence \(\le C\min\{m+1,\epsilon^{-2}\}\).
- Lower: \(L=\min\{m+1,\lfloor(s/(2H\epsilon))^2\rfloor\}\), energy
  \(\ge L(s/(2H))^2=C\min\{m+1,\epsilon^{-2}\}\).
- Therefore \(E_{\rm cond}=\Theta(\min\{m+1,\epsilon^{-2}\})\).

### 2.5 Joint energy

The joint bounds are independent of the conditional amplitude:

- lower: \(L=\min\{m+1,K_q(C\epsilon)\}\);
- upper: \(L=\min\{m+1,K_q(\epsilon/H)\}\).

The joint order remains \(\min\{m+1,\sqrt{\log(1/\epsilon)}\}\). No change.

### 2.6 Status

**VERIFIED.** The baseline was already correct; the final LaTeX adds the normalization steps and
the \(m+1\) truncation. No theorem statement, constant, or order changed. See
`Theorem-42-Repair.md`.

---

## 3. Propagation audit

### 3.1 Section 2.4

| Item | Result |
|---|---|
| Eq. (12) | \(F=\eta[r\ket0\bra0+(1-r)\ket1\bra1]\); correct |
| Eq. (13) | \(g(e)=\eta[r+(1-2r)e]\); consistent |
| \(r=0\) | \(g(0)=0\), \(g(1)=\eta\); no jump |
| \(r=1/2\) | \(g(0)=g(1)=\eta/2\); no jump |
| \(0<r<1/2\) | \(0<g(0)<g(1)\); jump |
| Theorem 2.2 | criterion \(0<g(0)<g(B)\); unaffected |
| Figure 1 | code correct; regenerated; CSV hash unchanged |
| Caption | \(\eta=0.65\), \(p_0=0.10\), \(p_1=0.35\), \(r=0,0.20\); matches code |

### 3.2 Section 4.2

| Item | Result |
|---|---|
| Lemma 4.1 | block inverse, constants; unaffected |
| Theorem 4.2 conditional lower | \(L=\min\{m+1,\lfloor(s/(2H\epsilon))^2\rfloor\}\); unchanged |
| Theorem 4.2 conditional upper | \(H/(s\sqrt L)\), \(L=\lceil(H/(s\epsilon))^2\rceil\); correct |
| Joint upper/lower | unaffected |
| Optimized pair budget | unaffected |
| Abstract/conclusion | conditional \(\epsilon^{-2}\), joint \(\sqrt{\log(1/\epsilon)}\); correct |

### 3.3 Appendix H

The v3.0.1 Lemma H.1 repair is preserved:

- split \(V<M^{3/4}\) / \(V\ge M^{3/4}\);
- low-variance Hellinger bound;
- high-variance Berry–Esseen \(M^{-1/8}\);
- Theorem H.1 statement unchanged.

No change was made to the H.1 proof in v3.0.2.

---

## 4. Core theorem consistency

| Result | Status | Basis |
|---|---|---|
| Theorem 2.1 | **VERIFIED** | Appendix A |
| Theorem 2.2 | **VERIFIED** | Appendix B; Eq. (12) application checked |
| Theorem 2.3 | **VERIFIED** | Appendix C |
| Theorem 4.1 | **VERIFIED** | §4.1 |
| Theorem 4.2 | **VERIFIED** | Lemma 4.1; conditional amplitude derivation; joint bounds |
| Theorem 5.1 | **VERIFIED** | §5.1 |
| Theorem 5.2 | **VERIFIED** | Appendix D |
| Theorem 5.3 | **VERIFIED** | Appendix E |
| Theorem H.1 | **VERIFIED** | Appendix H; v3.0.1 repair preserved |

All hypotheses are the stated ones. Constants depend on the stated parameters. The \(o(M)\),
\(o(n)\), and \(O(\epsilon^{-2})\), \(O(\sqrt{\log(1/\epsilon)})\) statements are uniform as
stated. The finite-horizon and asymptotic limits are not interchanged. The zero-budget boundary is
unchanged. The fixed peak support vs average budget distinction is unchanged. The adaptive
advantage is against the strongest preselected benchmark, with the \(0<g(E)<a_\star\) condition.

---

## 5. Numerical audit

- Six scripts run to completion (exit 0) in a clean directory.
- CSV hashes unchanged:
  - `instrument-rates.csv`: `E772CAB6…`
  - `positive_background_results.csv`: `F0F76076…`
- Figure 1 regenerated after adding Eq. (12) boundary assertions.
- Figure 4 LP optima:
  - 5 calls: `0.4083796698890241`
  - 10 calls: `0.3465811146847281`
  - 20 calls: `0.2774406243974477`
- All values are theoretical outputs, not experimental data.

**Status: VERIFIED.**

---

## 6. Errors found

**No new error was found.** The two reported erroneous forms are not present in the current
baseline. The baseline already contains the correct formulas. The final revision adds explicit
derivations; it does not change the mathematics.

The Appendix H error from v3.0.0 (the \(V<M^{4/3}\) low-variance inference) remains repaired in
v3.0.2.

---

## 7. Statement changes

**None.** The theorem statements, constants, orders, and numerical values are unchanged. The
LaTeX changes are:

1. an explicit derivation of the factor \(\eta\) in Eq. (12);
2. explicit normalization steps for the conditional amplitude in Theorem 4.2;
3. the \(m+1\) truncation sentence;
4. the supplement's P0 records;
5. the v3.0.2 URLs;
6. boundary assertions in `instrument_rates.py`.

No theorem was weakened, strengthened, or deleted.

---

## 8. Overall assessment

The paper is mathematically defensible under the stated assumptions. The two reported errors are
transcription/stale-version issues, not errors in the current 43-page baseline. The final v3.0.2
source makes both derivations explicit and preserves the v3.0.1 Appendix H repair. All core
theorems are **VERIFIED**; no unresolved fatal gap was found.

Residual risks are editorial/scope risks, not mathematical defects: partial novelty relative to
Huang–Lami–Wilde 2024 and Hsu–Wang 2025; restrictive assumptions; two independent parts; no
experiment; 44-page length. See `Submission-Checklist.md`.
