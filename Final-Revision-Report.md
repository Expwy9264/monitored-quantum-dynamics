# Final Revision Report — v3.0.2

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Author:** Yue Wang, Sichuan University
**ORCID:** [0009-0003-9619-2827](https://orcid.org/0009-0003-9619-2827)
**Version:** v3.0.2 (final submission revision of v3.0.1)
**Date:** 7 December 2026
**Folder:** `PRXQuantum-Submission-Final/`

---

## 1. What this revision does

This is the final submission revision. It does five things:

1. Independently re-derives Eq. (12) in Section 2.4 and checks every coefficient, boundary, and
   downstream use.
2. Independently re-derives the conditional-amplitude bound in Theorem 4.2 and checks the
   \(m+1\) truncation, conditional energy order, and joint bounds.
3. Checks the propagation of both formulas through Figure 1, Theorem 2.2, Lemma 4.1, the abstract,
   and the conclusion.
4. Preserves the v3.0.1 Appendix H repair.
5. Produces the final manuscript, supplement, audit records, reproduction package, and submission
   materials.

**The two erroneous forms quoted by the review are not present in the current 43-page baseline.**
The baseline already has the correct forms:

\[
F=\eta\bigl[r\ket0\bra0+(1-r)\ket1\bra1\bigr],
\qquad
g(e)=\eta[r+(1-2r)e],
\]

and

\[
\text{conditional amplitude}\le\frac{H}{s\sqrt L},
\qquad
L=\left\lceil\left(\frac{H}{s\epsilon}\right)^2\right\rceil.
\]

The review forms

\[
F=\eta r\ket0\bra0+(1-r)\ket1\bra1,
\qquad
\frac{H}{sL}
\]

are stale or transcribed from an earlier draft. They are **not** in the v3.0.0 or v3.0.1
sources/PDFs. The final revision adds explicit derivations to make the correctness auditable; it
does **not** change any formula, theorem statement, constant, or numerical value.

---

## 2. Eq. (12) — thermal-qubit opportunity effect

### 2.1 Derivation

Condition on the bath initial state.

- Flag \(1\to0\): bath initially excited (probability \(r\)), swap succeeds (probability
  \(\eta\)). Flag probability \(\eta r\); signal input effect \(\ket0\bra0\).
- Flag \(0\to1\): bath initially ground (probability \(1-r\)), swap succeeds (probability
  \(\eta\)). Flag probability \(\eta(1-r)\); signal input effect \(\ket1\bra1\).

Hence

\[
F=\eta r\ket0\bra0+\eta(1-r)\ket1\bra1
=\eta\bigl[r\ket0\bra0+(1-r)\ket1\bra1\bigr].
\]

The factor \(\eta\) multiplies **both** terms. For input excitation \(e\),

\[
g(e)=\Tr(F\rho_e)
=\eta[r(1-e)+(1-r)e]
=\eta[r+(1-2r)e].
\]

### 2.2 Boundaries

- \(r=0\): \(F=\eta\ket1\bra1\), \(g(0)=0\), \(g(1)=\eta\), \(g(e)=\eta e\). No jump.
- \(0<r<1/2\): \(g(0)=\eta r<g(1)=\eta(1-r)\). Jump.
- \(r=1/2\): \(F=(\eta/2)I\), \(g(0)=g(1)=\eta/2\). No jump.

### 2.3 Downstream

- Theorem 2.2's jump criterion \(0<g(0)<g(B)\) becomes \(0<r<1/2\), exactly as stated.
- The low-energy law at \(r=0\) is \(\gamma(E)=\eta E\min_iD_i+O(E^2)\).
- Figure 1 uses the correct `opportunity` function. The code now asserts the \(r=0,0.2,0.5\) and
  \(e=0,1\) boundaries. The CSV hash is unchanged.
- No other occurrence of the reported form exists in the source.

**No formula change was needed.** The LaTeX now contains the explicit derivation.

---

## 3. Theorem 4.2 — conditional-amplitude bound

### 3.1 Derivation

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

### 3.2 Energy orders

- Conditional upper: \(C\min\{m+1,\epsilon^{-2}\}\).
- Conditional lower: \(L=\min\{m+1,\lfloor(s/(2H\epsilon))^2\rfloor\}\), energy
  \(\ge L(s/(2H))^2=C\min\{m+1,\epsilon^{-2}\}\).
- Hence \(E_{\rm cond}=\Theta(\min\{m+1,\epsilon^{-2}\})\).
- Joint lower: \(L=\min\{m+1,K_q(C\epsilon)\}\).
- Joint upper: \(L=\min\{m+1,K_q(\epsilon/H)\}\).
- Hence \(E_{\rm joint}=\Theta(\min\{m+1,\sqrt{\log(1/\epsilon)}\})\).

The joint bounds and Lemma 4.1 are unaffected. **No theorem statement, constant, or order
changed.** The LaTeX now contains the explicit derivation and the truncation sentence.

---

## 4. Appendix H

The v3.0.1 repair is preserved unchanged:

\[
V<M^{3/4}\ \text{(Hellinger low-variance)},\qquad
V\ge M^{3/4}\ \text{(Berry--Esseen }M^{-1/8}\text{)}.
\]

Theorem H.1's statement is unchanged. No new edit was made to Appendix H in v3.0.2.

---

## 5. Core theorem consistency

| Result | Status |
|---|---|
| Theorem 2.1 | **VERIFIED** |
| Theorem 2.2 | **VERIFIED** |
| Theorem 2.3 | **VERIFIED** |
| Theorem 4.1 | **VERIFIED** |
| Theorem 4.2 | **VERIFIED** |
| Theorem 5.1 | **VERIFIED** |
| Theorem 5.2 | **VERIFIED** |
| Theorem 5.3 | **VERIFIED** |
| Theorem H.1 | **VERIFIED** |

**No theorem was modified, weakened, or deleted. No new assumption was added. No counterexample to
a stated theorem was found.**

---

## 6. Numerical checks

All six scripts run to completion (exit 0):

- `audit-count-compression.py`
- `budget_comparison.py`
- `instrument_rates.py`
- `reproduce.py`
- `positive_background.py`
- `generate_positive_figure.py`

CSV hashes unchanged:

- `instrument-rates.csv`: `E772CAB69A590BD6F55E1B7FFA680DF18044ED0E150AC04E9368D584BA3BE54B`
- `positive_background_results.csv`: `F0F76076A16912D1137D6D68361E79E65675562F52E09A3D2AA857779FD191D2`

Figure 4 LP optima:

| Calls | Optimal Bayes risk |
|---:|---:|
| 5 | `0.4083796698890241` |
| 10 | `0.3465811146847281` |
| 20 | `0.2774406243974477` |

All values are theoretical outputs, not experimental data. The numerical results are unchanged
from v1.1.0/v2.0.0/v3.0.0/v3.0.1.

---

## 7. Final files and hashes

| File | Size | SHA-256 |
|---|---:|---|
| `PRXQuantum-Manuscript.pdf` | 441,059 | `7620B947CCD054063349F6AF2B40BF60CBA3887A99126A645A4D64690B18E70A` |
| `Supplemental-Material.pdf` | 86,897 | `59817F956FA7B5BFCCFAE7C55606C6B56B7E3183226837A72CC7311C0BC9DF53` |
| `reproduction-code-and-data-v3.0.2.zip` | 293,517 | `EDE19D369B63657C0C96925EC3E13F9185B55BC11DAB5198BC2C4CED0EC1FAC8` |

The final PDF is 44 pp (43 pp baseline + one page of explicit derivations); the supplement is
5 pp.

---

## 8. GitHub

- Repository: <https://github.com/Expwy9264/monitored-quantum-dynamics>
- Release v3.0.2: <https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.2>
- Tag: `v3.0.2`
- Asset: `reproduction-code-and-data-v3.0.2.zip`
- SHA-256: `EDE19D369B63657C0C96925EC3E13F9185B55BC11DAB5198BC2C4CED0EC1FAC8`
- v3.0.1 and v3.0.0 remain historical releases.

---

## 9. AI disclosure

- **OpenAI Codex** (2026; exact build not recorded): original v1.1.0 assistance only.
- **DeepSeek Harness** (DeepSeek Flash model; exact build not recorded; 7 December 2026):
  v2.0.0/v3.0.0/v3.0.1 revisions and the v3.0.2 final submission revision.
- The final revision was **not** performed by Codex.
- The author set the direction, specified the checks, reviewed the audit records, and is
  responsible for the final text.

Full disclosure: `AI-Disclosure.md`.

---

## 10. Answers to the ten required questions

1. **Are both explicit mathematical errors fixed?**
   The two forms quoted by the review are not present in the current 43-page baseline; the baseline
   already has the correct forms. Both correct forms are independently re-derived and now explicit
   in the LaTeX. No formula change was needed. The mathematical issues are resolved/confirmed.

2. **Was Figure 1 recomputed?**
   Yes. `instrument_rates.py` was run; boundary assertions were added for \(r=0,0.2,0.5\) and
   \(e=0,1\); the figure and CSV were regenerated. The CSV hash is unchanged.

3. **Was Theorem 4.2 fully re-verified?**
   Yes. The conditional amplitude \(H/(s\sqrt L)\), the \(L=\lceil(H/(s\epsilon))^2\rceil\) choice,
   the \(m+1\) truncation, the conditional \(\Theta(\min\{m+1,\epsilon^{-2}\})\), the joint
   \(\Theta(\min\{m+1,\sqrt{\log(1/\epsilon)}\})\), and Lemma 4.1 are all checked.

4. **Is Appendix H preserved?**
   Yes. The \(V=M^{3/4}\) split, Hellinger low-variance bound, and Berry–Esseen high-variance bound
   are unchanged. Theorem H.1's statement is unchanged.

5. **Any new counterexample or error?**
   No. No counterexample to a stated theorem was found. The two reported forms are stale-version
   issues; the baseline is correct.

6. **Was any theorem modified, weakened, or deleted?**
   No. All theorem statements, constants, orders, and numerical values are unchanged. Only explicit
   derivations, boundary checks, and version strings were added.

7. **P0–P3 completion rates?**
   P0: 100% (all reported items checked; no formula change needed). P1: 100%. P2: 100%. P3: 100%.
   See `P0-P3-Completion-Matrix.md`.

8. **Main PRX Quantum desk-rejection risks?**
   Partial novelty relative to Huang–Lami–Wilde 2024 and Hsu–Wang 2025; restrictive assumptions
   (trace matching, frontier readability, fresh environments, finite support); two mathematically
   independent parts; no experiment; 44-page length; the zero-budget jump may be viewed as a model
   artifact.

9. **Is it truly READY FOR PRX QUANTUM SUBMISSION?**
   Yes, under the twelve acceptance criteria in the task. The residual risks are editorial/scope
   risks, not unresolved mathematical defects.

10. **Exact paths of the final PDF, LaTeX, and submission materials?**
    - `PRXQuantum-Submission-Final/PRXQuantum-Manuscript.pdf`
    - `PRXQuantum-Submission-Final/manuscript.tex`
    - `PRXQuantum-Submission-Final/references.bib`
    - `PRXQuantum-Submission-Final/Supplemental-Material.pdf`
    - `PRXQuantum-Submission-Final/Cover-Letter.md`
    - `PRXQuantum-Submission-Final/AI-Disclosure.md`
    - `PRXQuantum-Submission-Final/Data-Availability.md`
    - `PRXQuantum-Submission-Final/Submission-Checklist.md`
    - `PRXQuantum-Submission-Final/reproduction-code/`
    - `PRXQuantum-Submission-Final/numerical-data/`

---

## 11. Residual risks

These are editorial/scope risks, not mathematical defects:

1. Partial novelty relative to Huang–Lami–Wilde 2024 and Hsu–Wang 2025.
2. Restrictive assumptions.
3. Two mathematically independent parts.
4. No experiment/device data.
5. 44-page length.
6. The zero-budget jump may be viewed as a model artifact.

The PRX Quantum fit is plausible but not assured. See `Submission-Checklist.md` and
`Novelty-Comparison.md`.

---

## 12. Final verdict

**READY FOR PRX QUANTUM SUBMISSION (v3.0.2).**
