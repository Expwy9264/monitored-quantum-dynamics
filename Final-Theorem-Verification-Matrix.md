# Final Theorem Verification Matrix — v3.0.1

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.1 (final mathematical repair of v3.0.0)
**Date:** 7 December 2026
**Status legend:** **VERIFIED** = independently reconstructed from the definitions; **PLAUSIBLE** =
model-level/standard but not fully re-derived; **UNVERIFIED** = no independent proof obtained;
**INCORRECT** = false step or counterexample found.

---

## 1. Core theorem matrix

| Result | Status | Independent basis | Counterexample search | Remaining issue |
|---|---|---|---|---|
| **Theorem 2.1** (exact instrument reduction) | **VERIFIED** | Appendix A: likelihood factorization, count sufficiency, support preservation, both directions | sharpness examples for failed assumptions; no counterexample under Assumptions 2.1–2.4 | requires trace matching, frontier readability, fresh environments, finite support |
| **Theorem 2.2** (exact binary exponent and zero-budget jump) | **VERIFIED** | Appendix B: Lemma B.2 (uniform tilted asymptotics), peak domination, minimax identity, corridor, low-energy expansion | no counterexample; numerical checks `budget_comparison.py`, `reproduce.py` | scalar Bayes exponent, not the full region; \(D_0,D_1\) finite by common support |
| **Theorem 2.3** (multi-hypothesis) | **VERIFIED** | Appendix C: Lemmas C.1–C.3, conditional-pair converse, union bound, common offset | no counterexample; zero-probability/common-support cases checked | third-candidate term is the most intricate; \(K\) fixed |
| **Theorem 4.1** (conditional/joint vacuum frontier) | **VERIFIED** | §4.1: filling rule, \(e^{-1}\) ratio, joint interval, \(K_q\) expansion | brute-force filling checks; no counterexample | joint case is a two-sided bound, not exact |
| **Theorem 4.2** (stability under vacuum floor) | **VERIFIED** | §4.2, Lemma 4.1: domains/ranges, HS bound, finite nilpotent inverse, Neumann series, explicit \(BR=RB=I\), uniform constants; energy orders | independent symbolic/numerical checks; no counterexample | constants depend on \(q,c\); not uniform as \(q\uparrow1\) |
| **Theorem 5.1** (history-wise cap) | **VERIFIED** | §5.1: common substate, tower property, history-wise risk | no counterexample | standard convexity argument |
| **Theorem 5.2** (exact finite LP) | **VERIFIED** | Appendix D: Lemmas D.1–D.3 (perspective, mass lower bound for both problems, exact projection equivalence) | independent LP; Figure 4 three optima; no relaxation gap | requires strictly increasing \(g\) (one-count model) |
| **Theorem 5.3** (averaged-budget exponent) | **VERIFIED** | Appendix E: converse (common trace, mass, cap) + threshold policy + both budgets | `positive_background.py`; numerical exponent checks | specialization of Theorem 2.2; finite-horizon optimality from Theorem 5.2 |
| **Theorem H.1** (preselected-schedule benchmark) | **VERIFIED** | Appendix H: Lemma H.1 repaired; converse via Jensen/envelope/budget; attainment via two-point time sharing, integer rounding, random cyclic shift; strict advantage via Lemma H.2 | explicit four-benchmark comparison; no counterexample | strict statement only for \(0<g(E)<a_\star\); boundary cases stated |

---

## 2. Supporting lemmas

| Lemma | Status | Basis |
|---|---|---|
| Lemma B.2 (uniform tilted-measure asymptotics) | **VERIFIED** | Berry–Esseen + variance dichotomy + endpoint analysis; \(O(n^{2/3})\) uniform |
| Lemma 4.1 (two-sided inverse) | **VERIFIED** | explicit block inverse; \(B_\psi R=RB_\psi=I\) |
| Lemmas C.1–C.3 (thresholds, third candidate, last baseline) | **VERIFIED** | Appendix C |
| Lemmas D.1–D.3 (perspective, mass, finite LP) | **VERIFIED** | Appendix D |
| Lemma H.1 (uniform fixed-sequence lower bound) | **VERIFIED** | v3.0.1 repair: \(V<M^{3/4}\) Hellinger; \(V\ge M^{3/4}\) Berry–Esseen \(M^{-1/8}\) |
| Lemma H.2 (envelope bounds) | **VERIFIED** | compact convex hull; at most two energies; strict inequality for \(0<g(E)<a_\star\) |

---

## 3. Other claims

| Claim | Status | Basis / caveat |
|---|---|---|
| Numerical values in the text, Figures 1–4, and the finite LP | **VERIFIED** | six scripts exit 0; CSV hashes `E772CAB6…`, `F0F76076…`; 60-digit recomputation; independent LP |
| Figure 4 three LP optima | **VERIFIED** | 5 calls \(0.4083796698890241\); 10 calls \(0.3465811146847281\); 20 calls \(0.2774406243974477\) |
| Physical-device implementation | **PLAUSIBLE** | model-level operation list; no device data; no measured performance claimed |
| Novelty relative to Huang–Lami–Wilde 2024 / Hsu–Wang 2025 | **PARTIALLY PRIOR** | reduction technique and simultaneous-budget principle are prior; new elements are the instrument class, \(g(e)\), zero-budget jump, and finite LP |
| PRX Quantum editorial fit | **PLAUSIBLE** | in scope; strong specialist contribution; “exceptional” standard not guaranteed |

---

## 4. Errors found and corrected

1. **Lemma H.1 low-variance inference (v3.0.0, Appendix H).**
   The v3.0.0 proof split at \(V=M^{4/3}\) and inferred
   \(\sum_t f(e_t)\le c_2V<c_2M^{4/3}=o(M)\). This is false because
   \(M^{4/3}/M=M^{1/3}\to\infty\). **Corrected** in v3.0.1: split at \(M^{3/4}\), low-variance
   Hellinger bound, high-variance Berry–Esseen error \(M^{-1/8}\).

2. **Independent-probe benchmark direction (v3.0.0, Appendix B.2).**
   The text said the schedule envelope is “no larger” than \(C_{g(E)}(s_\ast)\). Since the point
   mass at \(E\) is admissible, the envelope is **no smaller**. **Corrected** to
   \(\widehat f(E)\ge f(E)=C_{g(E)}(s_\ast)\), with the four benchmark classes stated explicitly.

3. **Theorem H.1 attainment rounding (v3.0.0, Appendix H).**
   The v3.0.0 text said filling the remainder with \(e_-\) or \(e_+\) “only lowers” the average
   energy; filling with \(e_+\) need not. **Corrected** in v3.0.1: use \(n_-=\lfloor\lambda_-M\rfloor\),
   \(n_+=M-n_-\), and replace one \(e_+\) by \(e_-\) if the average exceeds \(E\). The point-mass
   case is handled separately.

4. **Appendix H \(R''\) sign (earlier v3.0.0 draft).**
   The draft wrote \(-R''(s_\ast)>0\). \(R\) is strictly convex and \(s_\ast\) is its minimizer, so
   \(R''(s_\ast)>0\). Corrected.

No theorem statement was weakened. No new assumption was added. No counterexample to a stated
theorem was found.

---

## 5. Final status

- **Core theorems:** 9/9 **VERIFIED**.
- **Supporting lemmas:** 10/10 **VERIFIED** (B.2; 4.1; C.1–C.3; D.1–D.3; H.1–H.2).
- **Numerical claims:** **VERIFIED**.
- **Physical-device claims:** **PLAUSIBLE**.
- **Novelty:** **PARTIALLY PRIOR**.
- **UNVERIFIED:** 0.
- **INCORRECT:** 0.

**Overall: the mathematical core is defensible under the stated assumptions. The PRX Quantum fit
is assessed separately in `Submission-Checklist.md`; it is a scope/editorial risk, not a
mathematical defect.**
