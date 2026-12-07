# Final Theorem Verification Matrix — v3.0.2

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.2 (final submission revision of v3.0.1)
**Date:** 7 December 2026
**Status legend:** **VERIFIED** = independently reconstructed from the definitions; **PLAUSIBLE** =
model-level/standard but not fully re-derived; **UNVERIFIED** = no independent proof obtained;
**INCORRECT** = false step or counterexample found.

---

## 1. Core theorem matrix

| Result | Status | Independent basis | Counterexample search | Remaining issue |
|---|---|---|---|---|
| **Theorem 2.1** (exact instrument reduction) | **VERIFIED** | Appendix A: factorization, count sufficiency, support preservation, both directions | sharpness examples for failed assumptions; none under Assumptions 2.1–2.4 | requires trace matching, frontier readability, fresh environments, finite support |
| **Theorem 2.2** (exact binary exponent and zero-budget jump) | **VERIFIED** | Appendix B: Lemma B.2, peak domination, minimax identity, corridor, low-energy expansion; Eq. (12) application checked | no counterexample; `budget_comparison.py`, `reproduce.py` | scalar Bayes exponent, not the full region |
| **Theorem 2.3** (multi-hypothesis) | **VERIFIED** | Appendix C: Lemmas C.1–C.3, conditional-pair converse, union bound | no counterexample | third-candidate term most intricate; \(K\) fixed |
| **Theorem 4.1** (vacuum frontier) | **VERIFIED** | §4.1: filling rule, \(e^{-1}\) ratio, joint interval, \(K_q\) | no counterexample | joint is a two-sided bound |
| **Theorem 4.2** (stability and energy orders) | **VERIFIED** | §4.2, Lemma 4.1: block inverse, \(BR=RB=I\), constants \(q,c\); conditional amplitude \(H/(s\sqrt L)\) derived; joint bounds | no counterexample | constants not uniform as \(q\uparrow1\) |
| **Theorem 5.1** (history-wise cap) | **VERIFIED** | §5.1: common substate, tower property | no counterexample | standard |
| **Theorem 5.2** (exact finite LP) | **VERIFIED** | Appendix D: Lemmas D.1–D.3 | independent LP; Figure 4 | requires strictly increasing \(g\) |
| **Theorem 5.3** (averaged-budget exponent) | **VERIFIED** | Appendix E: converse + threshold policy + both budgets | numerical | specialization of Theorem 2.2 |
| **Theorem H.1** (preselected-schedule benchmark) | **VERIFIED** | Appendix H: H.1 repair preserved; converse/attainment/strict advantage | four-benchmark comparison | strict only for \(0<g(E)<a_\star\) |

---

## 2. The two reported items

| Item | Reported form | Current baseline | Status |
|---|---|---|---|
| Eq. (12) | \(F=\eta r\ket0\bra0+(1-r)\ket1\bra1\) | \(F=\eta[r\ket0\bra0+(1-r)\ket1\bra1]\) | **VERIFIED**; reported form not present; derivation added |
| Eq. (13) | — | \(g(e)=\eta[r+(1-2r)e]\) | **VERIFIED**; consistent with Eq. (12) |
| Theorem 4.2 amplitude | \(H/(sL)\) | \(H/(s\sqrt L)\) | **VERIFIED**; reported form not present; derivation added |
| \(r=0\) | — | \(g(0)=0\), \(g(1)=\eta\), no jump | **VERIFIED** |
| \(r=1/2\) | — | \(g(0)=g(1)=\eta/2\), no jump | **VERIFIED** |
| \(L=\lceil(H/(s\epsilon))^2\rceil\) | — | \(H/(s\sqrt L)\le\epsilon\) | **VERIFIED** |
| \(m+1\) truncation | — | energy \(\le m+1\), other branch | **VERIFIED** |
| Conditional energy | — | \(\Theta(\min\{m+1,\epsilon^{-2}\})\) | **VERIFIED** |
| Joint energy | — | \(\Theta(\min\{m+1,\sqrt{\log(1/\epsilon)}\})\) | **VERIFIED** |

---

## 3. Supporting lemmas

| Lemma | Status |
|---|---|
| Lemma B.2 (uniform tilted asymptotics) | **VERIFIED** |
| Lemma 4.1 (two-sided inverse) | **VERIFIED** |
| Lemmas C.1–C.3 (thresholds, third candidate, last baseline) | **VERIFIED** |
| Lemmas D.1–D.3 (perspective, mass, finite LP) | **VERIFIED** |
| Lemma H.1 (uniform fixed-sequence bound) | **VERIFIED** (v3.0.1 repair preserved) |
| Lemma H.2 (envelope bounds) | **VERIFIED** |

---

## 4. Other claims

| Claim | Status | Basis / caveat |
|---|---|---|
| Numerical values, Figures 1–4, finite LP | **VERIFIED** | six scripts exit 0; CSV hashes `E772CAB6…`, `F0F76076…` |
| Figure 1 Eq. (12) implementation | **VERIFIED** | `opportunity` function; boundary assertions; CSV unchanged |
| Figure 4 three LP optima | **VERIFIED** | 5: `0.4083796698890241`; 10: `0.3465811146847281`; 20: `0.2774406243974477` |
| Physical-device implementation | **PLAUSIBLE** | model-level operation list; no device data |
| Novelty | **PARTIALLY PRIOR** | reduction and simultaneous-budget principle are prior |

---

## 5. Errors and statement changes

- **No new error found.**
- The two reported forms are not present in the current baseline; the correct forms were already
  there. The final revision adds explicit derivations.
- The v3.0.0 Appendix H error remains repaired in v3.0.2.
- **No theorem statement was modified, weakened, or deleted.**
- **No new assumption was added.**
- **No counterexample to a stated theorem was found.**

---

## 6. Final status

- Core theorems: 9/9 **VERIFIED**.
- Supporting lemmas: 10/10 **VERIFIED**.
- Numerical claims: **VERIFIED**.
- Physical-device claims: **PLAUSIBLE**.
- Novelty: **PARTIALLY PRIOR**.
- **UNVERIFIED: 0.**
- **INCORRECT: 0.**

**Overall: mathematically defensible under the stated assumptions. The PRX Quantum fit is a
scope/editorial risk, not a mathematical defect.**
