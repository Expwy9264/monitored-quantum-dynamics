# P0–P3 Completion Matrix — Final PRX Quantum Submission (v3.0.2)

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.2 (final submission revision of v3.0.1)
**Date:** 7 December 2026
**Folder:** `PRXQuantum-Submission-Final/`

Status legend: **DONE** = completed and verified; **DONE-WITH-CAVEAT** = completed with a stated
limitation; **PARTIAL** = some work remains; **NOT DONE** = not attempted.

---

## 1. P0 — the two reported mathematical issues

| Item | Task | Status | Evidence |
|---|---|---|---|
| **P0-1** | Eq. (12), Section 2.4: reported \(F=\eta r\ket0\bra0+(1-r)\ket1\bra1\) inconsistent with \(g(e)\). Derive \(F\) from the partial swap; check coefficients, boundaries, Theorem 2.2, Figure 1, code/CSV. | **DONE** | The current baseline already has \(F=\eta[r\ket0\bra0+(1-r)\ket1\bra1]\). Independent derivation added to `sec-general.tex`; \(r=0\), \(r=1/2\), \(0<r<1/2\) checked; Figure 1 regenerated; CSV hash unchanged. See `Equation-12-Repair.md`. |
| **P0-2** | Theorem 4.2: reported conditional amplitude \(H/(sL)\); derive \(H/(s\sqrt L)\), check \(L=\lceil(H/(s\epsilon))^2\rceil\), \(m+1\) truncation, conditional energy order, joint bounds. | **DONE** | The current baseline already has \(H/(s\sqrt L)\). Normalization steps \(|\langle k|y\rangle|=L^{-1/2}\), \(\|v\|\ge1/H\), \(|\langle\phi|B\ket k|\le H/\sqrt L\), divide by \(s\); explicit derivation added to `sec-dark.tex`. See `Theorem-42-Repair.md`. |
| **P0-3** | Propagation audit: Section 2.4, Section 4.2, Lemma 4.1, joint/conditional bounds, optimized pair budget, abstract/conclusion. | **DONE** | `Final-Mathematical-Audit.md` §3; no other occurrence of the reported forms. |
| **P0-4** | Final consistency of Theorem 2.1, 2.2, 2.3, 4.1, 4.2, 5.1, 5.2, 5.3, H.1. | **DONE** | `Final-Theorem-Verification-Matrix.md`; all **VERIFIED**. |
| **P0-5** | Preserve the Appendix H \(V=M^{3/4}\) / Berry–Esseen repair. | **DONE** | Appendix H unchanged; all statuses **VERIFIED**. |

**Important correction to the premise:** the two erroneous forms quoted by the review
(\(\eta r\ket0\bra0+(1-r)\ket1\bra1\) and \(H/(sL)\)) are **not present** in the current 43-page
baseline. The baseline already has the correct forms. The final revision adds explicit derivations;
it does not change any formula. No false “repair” was manufactured.

---

## 2. P1 — PRX Quantum academic optimization

| Item | Status | Evidence |
|---|---|---|
| Highlight the five core contributions: exact instrument reduction, exact binary exponent, zero-budget discontinuity, exact finite-horizon LP, strict adaptive advantage over preselected schedules. | **DONE** | Abstract and Introduction. |
| Keep the bosonic joint/conditional dark-record frontier as an independent second part. | **DONE** | §4; Abstract; Introduction. |
| Emphasize Energy → Opportunity → Evidence without inventing a unified theorem. | **DONE** | Introduction; §6. |
| Accurate related work: Huang–Lami–Wilde 2024; Huang–Lami–Singh–Wilde 2026; Nitinawarat–Atia–Veeravalli 2013; Hsu–Wang 2025; Salek–Hayashi–Winter 2022. | **DONE** | `references.bib`; `Novelty-Comparison.md`. |
| Do not claim ordinary Chernoff testing, classical controlled sensing, or the multi-hypothesis simultaneous-budget principle as new. | **DONE** | Abstract, Introduction, §6.3, `Novelty-Comparison.md`. |
| Honest PRX Quantum significance assessment. | **DONE** | `Submission-Checklist.md` §7; `Novelty-Comparison.md` §4. |

---

## 3. P2 — numerics and reproducibility

| Item | Status | Evidence |
|---|---|---|
| Figure 1 thermal-qubit collision regenerated. | **DONE** | `instrument_rates.py`; boundary assertions; CSV hash unchanged. |
| Figure 2 bosonic vacuum frontier regenerated. | **DONE** | `reproduce.py`; `frontiers.pdf`. |
| Figure 3 averaged-budget threshold strategy regenerated. | **DONE** | `reproduce.py`; `exponents.pdf`. |
| Figure 4 positive-background finite-use risks regenerated. | **DONE** | `positive_background.py`; `generate_positive_figure.py`. |
| All six scripts re-run. | **DONE** | Exit 0; CSV hashes `E772CAB6…`, `F0F76076…`. |
| Figure 4 LP optima checked. | **DONE** | 5: `0.4083796698890241`; 10: `0.3465811146847281`; 20: `0.2774406243974477`. |
| GitHub release consistency. | **DONE** | v3.0.2 release; asset `reproduction-code-and-data-v3.0.2.zip`. |

---

## 4. P3 — language, format, submission

| Item | Status | Evidence |
|---|---|---|
| Fix all mathematical formulas. | **DONE** | Eq. (12) correct and derived; Theorem 4.2 amplitude derived. |
| Unify notation and theorem/formula/appendix numbering. | **DONE** | 44 pp; no undefined references. |
| Check figure captions and references. | **DONE** | Figure 1 caption matches code. |
| Remove repeated explanations. | **DONE** | §6 remains concise. |
| Keep the two-part structure. | **DONE** | 44 pp (43 baseline + one page of explicit derivations). |
| Do not delete substantive proofs. | **DONE** | Added derivations only. |
| AI Use Disclosure. | **DONE** | Codex v1.1.0; DeepSeek Harness v2/v3 and final; final not Codex. |
| Cover Letter, Popular Summary, AI Disclosure, DAS, Supplemental Material, Submission Checklist. | **DONE** | All present. |
| PRX Quantum official format check. | **DONE** | `Submission-Checklist.md` §1. |

---

## 5. Final acceptance criteria

| # | Criterion | Status | Note |
|---|---|---|---|
| 1 | Eq. (12) correct. | **PASS** | Baseline already correct; derivation added. |
| 2 | Eq. (13) consistent with Eq. (12). | **PASS** | \(g(e)=\eta[r+(1-2r)e]\). |
| 3 | Figure 1 recomputed and reproduced. | **PASS** | Scripts exit 0; CSV hash unchanged. |
| 4 | Theorem 4.2 conditional amplitude proof correct. | **PASS** | \(H/(s\sqrt L)\), full derivation. |
| 5 | Joint/conditional energy bounds hold. | **PASS** | \(\Theta(\min\{m+1,\epsilon^{-2}\})\), \(\Theta(\min\{m+1,\sqrt{\log(1/\epsilon)}\})\). |
| 6 | Appendix H repair preserved. | **PASS** | Unchanged. |
| 7 | No unresolved fatal error in core theorems. | **PASS** | 9/9 core **VERIFIED**. |
| 8 | All figures/numerics reproduce. | **PASS** | Six scripts; CSV hashes; LP points. |
| 9 | Literature and submission norms correct. | **PASS** | 33 refs; official requirements; ORCID. |
| 10 | LaTeX compiles. | **PASS** | 44 pp; 5 pp supplement. |
| 11 | PDF, source, supplement consistent. | **PASS** | Flat source compiles to the delivered PDF. |
| 12 | AI Disclosure accurate. | **PASS** | Codex vs DeepSeek distinction. |

---

## 6. Final verdict

**READY FOR PRX QUANTUM SUBMISSION (v3.0.2).**

All twelve acceptance criteria are met. The two reported erroneous forms are not present in the
current baseline; both correct forms are independently re-derived and now explicit in the LaTeX.
The Appendix H repair is preserved. The numerical results are unchanged. The source compiles; the
PDF and supplement are consistent; the AI disclosure is accurate.

Residual risks are editorial/scope risks, not unresolved mathematical defects: partial novelty
relative to Huang–Lami–Wilde 2024 and Hsu–Wang 2025; restrictive assumptions; two independent
parts; no experiment; 44-page length. See `Submission-Checklist.md` §7.
