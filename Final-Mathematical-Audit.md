# Final Mathematical Audit — v3.0.1

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.1 (final mathematical repair of v3.0.0)
**Date:** 7 December 2026
**Baseline:** v3.0.0, 43 pp, `PRXQuantum-Final-Revision/`
**Final:** 43 pp, `PRXQuantum-Final/`
**Auditor:** DeepSeek Harness coding agent (DeepSeek Flash model; exact build not recorded)

---

## 0. Executive summary

The v3.0.0 manuscript contained one genuine mathematical error in Appendix H: the low-variance
case of Lemma H.1 inferred \(\sum_t f(e_t)=o(M)\) from \(V<M^{4/3}\), which is false because
\(M^{4/3}/M\to\infty\). The error is repaired in v3.0.1 by splitting at \(V=M^{3/4}\), using a
Hellinger-affinity bound in the low-variance case and Berry–Esseen in the high-variance case.
Theorem H.1 is re-verified; its statement is unchanged. The adaptive-advantage claims remain
supported, with the four benchmark classes stated explicitly. Theorem 4.2 is re-verified; no
change. All other core theorems are rechecked and remain **VERIFIED** under their stated
assumptions.

**No theorem statement was weakened. No new assumption was added. No counterexample to a stated
theorem was found.**

| Item | Status |
|---|---|
| P0-1 Lemma H.1 | **VERIFIED** (repaired) |
| P0-2 Theorem H.1 | **VERIFIED** |
| P0-3 adaptive strict advantage | **VERIFIED** (boundary cases stated) |
| P0-4 Theorem 4.2 | **VERIFIED** |
| Theorems 2.1, 2.2, 2.3, 4.1, 5.1, 5.2, 5.3 | **VERIFIED** |
| Numerical claims | **VERIFIED** |
| Physical-device claims | **PLAUSIBLE** |
| Novelty | **PARTIALLY PRIOR** |

---

## 1. P0-1 — Lemma H.1

### 1.1 The error

The v3.0.0 proof used

\[
V<M^{4/3}\ \Longrightarrow\ \sum_t f(e_t)\le c_2V<c_2M^{4/3}\stackrel{?}{=}o(M).
\]

The last step is false: \(M^{4/3}\) is superlinear. \(V\) can be of order \(M\), and then
\(\sum_t f(e_t)\) is not necessarily \(o(M)\). The subsequent “trivial bound” was not justified.

### 1.2 The repair

- **Low variance** \(V<M^{3/4}\): \(\sum_t f(e_t)\le c_2V<c_2M^{3/4}=o(M)\).
  Let \(H_M\) be the Hellinger affinity. Then
  \[
  H_M=\mathbb E_0[e^{L_M/2}]
  =\prod_t(1-a_t+a_tR(1/2))
  =e^{-\sum_tC_{a_t}(1/2)}
  \ge e^{-\sum_tf(e_t)}.
  \]
  Since \(R_M=1-\mathrm{TV}(P_0,P_1)\ge1-\sqrt{1-H_M^2}\ge H_M^2/2\),
  \[
  R_M\ge\frac12e^{-2\sum_tf(e_t)}=e^{-\sum_tf(e_t)-o(M)}.
  \]
  No tilted CLT is used.
- **High variance** \(V\ge M^{3/4}\): the product tilted law at the common \(s_\ast\) has mean zero.
  Berry–Esseen gives error \(O(M^{-1/8})\). The window \(\Delta_M=\sqrt{V\log M}=o(M)\) has
  probability at least \(1/3\). The change of measure gives
  \[
  R_M\ge\frac13e^{-\sum_tf(e_t)-s_\ast\Delta_M}
  =e^{-\sum_tf(e_t)-o(M)}.
  \]

The two cases are exhaustive. All constants are uniform over sequences. The conclusion (H.1) is
unchanged. See `Lemma-H1-Repair.md` for the ten-point check.

### 1.3 Status

**VERIFIED.**

---

## 2. P0-2 — Theorem H.1

### 2.1 Converse

For each seed, Lemma H.1 gives \(R_M(s)\ge e^{-Mf_{\rm seq}(s)-o(M)}\). Jensen for the convex
exponential, the envelope inequality \(f_{\rm seq}(s)\le\widehat f(\bar e(s))\), concavity of
\(\widehat f\), and the budget \(\sum_sp_s\bar e(s)\le E\) give

\[
R_M\ge e^{-M\widehat f(E)-o(M)}.
\]

The Jensen direction is correct; the budget is per-round averaged over the seed; no total-budget
substitution is made.

### 2.2 Achievability

The envelope is attained by a mixture of at most two energies (Lemma H.2). If the maximizer is a
point mass, use the constant sequence. Otherwise, use \(n_-=\lfloor\lambda_-M\rfloor\),
\(n_+=M-n_-\), replace one \(e_+\) by \(e_-\) if the average exceeds \(E\), and draw a uniform
random cyclic shift. The shift makes the marginal at every round equal to the time average, so the
per-round budget holds. The Chernoff bound at \(s_\ast\) gives the matching upper bound.

### 2.3 Strict advantage

Lemma H.2 gives \(\widehat f(E)<\min\{\Gamma_0,\Gamma_1\}\) for \(0<g(E)<a_\star\). The proof is
not merely pointwise: the supremum is attained, at least one component has positive energy, and
the strict inequalities survive the mixture and the concavity of \(g\). This covers all
time-sharing distributions.

### 2.4 Four benchmark classes

| Class | Best exponent | Relation |
|---|---|---|
| Fixed-energy independent probe | \(f(E)=C_{g(E)}(s_\ast)\) | \(\le\widehat f(E)\) |
| Deterministic preselected schedule | \(\le\widehat f(E)\) | average of \(f(e_t)\) |
| Randomized time sharing | \(=\widehat f(E)\) | Theorem H.1 |
| Adaptive | \(=\min\{\Gamma_0,\Gamma_1\}\) | Theorem 2.2 |

For \(0<g(E)<a_\star\), the adaptive exponent is strictly larger than all three preselected
benchmarks. The theorem compares with the **strongest** benchmark, not merely the fixed-energy
probe.

### 2.5 Status

**VERIFIED.** Statement unchanged; boundary cases \(g(E)=0\), \(g(E)=a_\star\), \(E=0\) stated.

---

## 3. P0-3 — Adaptive strict advantage

The paper's claims are:

- Theorem 2.2: for \(0<g(E)<a_\star\), the adaptive exponent strictly exceeds that of independent
  probes with per-use mean at most \(E\).
- Appendix B.2: the comparison includes deterministic schedules and randomized time sharing, via
  the envelope \(\widehat f(E)\).
- Appendix H: the best preselected-schedule exponent is \(\widehat f(E)\); the adaptive exponent is
  strictly larger.

These are consistent. The v3.0.0 sentence “the envelope is no larger than \(C_{g(E)}(s_\ast)\)”
was wrong in direction; it is now \(\widehat f(E)\ge f(E)=C_{g(E)}(s_\ast)\). The strict comparison
is with the strongest benchmark, so it does not substitute the weak fixed-energy comparison for the
stronger schedule comparison.

Boundary cases: \(g(E)=0\) and \(g(E)=a_\star\) do not support strict improvement; \(E=0\) is the
zero-budget case, treated separately. The theorem states \(E>0\) and \(0<g(E)<a_\star\).

**Status: VERIFIED.**

---

## 4. P0-4 — Theorem 4.2

The block decomposition

\[
B_\psi=\begin{pmatrix}T&0\\G&D\end{pmatrix}
\]

is correct. \(T=\psi_0(I+N)\) with \(N^{L_0}=0\), so
\(T^{-1}=\psi_0^{-1}\sum_{j=0}^{L_0-1}(-N)^j\). \(D=\psi_0I_Q+QK_\psi Q\) with
\(\|QK_\psi Q\|_{\rm HS}\le\sqrt c/2\), so the Neumann series converges and
\(\|D^{-1}\|\le2/\sqrt c\). \(G=QK_\psi P\) with \(\|G\|\le J_q\). The block inverse

\[
R=\begin{pmatrix}T^{-1}&0\\-D^{-1}GT^{-1}&D^{-1}\end{pmatrix}
\]

satisfies \(B_\psi R=RB_\psi=I\) by direct multiplication. The identities extend from finite
sequences by density and boundedness. The norm bound depends only on \(q,c\). The conditional
energy is \(\min\{m+1,\epsilon^{-2}\}\); the joint energy is
\(\min\{m+1,\sqrt{\log(1/\epsilon)}\}\), with the joint frontier a two-sided bound of fixed
additive width. The constants are not uniform as \(q\uparrow1\), as stated.

**Status: VERIFIED.** No change to the statement.

---

## 5. Other core theorems

| Theorem | Status | Basis |
|---|---|---|
| 2.1 | **VERIFIED** | Appendix A; factorization, count sufficiency, support preservation, both directions |
| 2.2 | **VERIFIED** | Appendix B; Lemma B.2, peak domination, minimax identity, corridor, low-energy |
| 2.3 | **VERIFIED** | Appendix C; Lemmas C.1–C.3, conditional-pair converse, union bound |
| 4.1 | **VERIFIED** | §4.1; filling rule, \(e^{-1}\) ratio, joint interval, \(K_q\) |
| 5.1 | **VERIFIED** | §5.1; common substate, tower property |
| 5.2 | **VERIFIED** | Appendix D; Lemmas D.1–D.3, exact finite LP |
| 5.3 | **VERIFIED** | Appendix E; converse and threshold policy, both budgets |

No new error was found in these proofs. The only changes are the H.1 repair, the benchmark
direction correction in Appendix B.2, the H.1 attainment rounding clarification, and editorial
updates (ORCID, AI disclosure, v3.0.1 URLs).

---

## 6. Numerical audit

- Six scripts run to completion (exit 0) in a clean directory.
- CSV hashes unchanged: `E772CAB6…` (`instrument-rates.csv`), `F0F76076…`
  (`positive_background_results.csv`).
- Figure 4 LP optima recomputed:
  - 5 calls: `0.4083796698890241`
  - 10 calls: `0.3465811146847281`
  - 20 calls: `0.2774406243974477`
- The paper's Figure 4 markers use these three values.
- The numbers are theoretical outputs, not experimental data.

**Status: VERIFIED.**

---

## 7. Errors and statement changes

### 7.1 Errors found and corrected

1. Lemma H.1 low-variance inference (v3.0.0): \(V<M^{4/3}\Rightarrow\sum f=o(M)\) is false.
   Repaired in v3.0.1.
2. Appendix B.2 benchmark direction: “no larger” should be “no smaller”; corrected.
3. Theorem H.1 attainment rounding: filling with \(e_+\) need not lower the average; corrected
   with an explicit replacement and point-mass case.
4. Appendix H \(R''\) sign: \(R\) is convex and \(s_\ast\) is its minimizer; \(R''(s_\ast)>0\).
   Corrected (this was already corrected in v3.0.0).

### 7.2 Statement changes

**None.** The theorem statements of 2.1–2.3, 4.1–4.2, 5.1–5.3, and H.1 are unchanged. The
repair is a proof repair, not a scope change. The only textual qualification is the explicit
statement of the boundary cases \(g(E)=0\), \(g(E)=a_\star\), \(E=0\) for the strict advantage,
which were already implicit in the theorem's hypothesis \(0<g(E)<a_\star\).

### 7.3 Counterexamples

No counterexample to a stated theorem. The counterexamples in the paper are to strengthenings or
misreadings: dropping frontier readability, dropping trace matching, repeating a hidden mark,
infinite-dimensional support, total versus roundwise budget, treating the joint frontier as exact,
reading Theorem 2.3 as the full region, etc.

---

## 8. Overall assessment

The mathematical core is defensible under the stated assumptions. The only genuine error in
v3.0.0 was the Lemma H.1 low-variance inference; it is repaired with a simpler and stricter
argument. The theorem statements are unchanged. The adaptive advantage is supported against the
strongest preselected benchmark, not merely the fixed-energy probe. Theorem 4.2 is re-verified.

Residual risks are editorial/scope risks, not unresolved mathematical defects: partial novelty
relative to Huang–Lami–Wilde 2024 and Hsu–Wang 2025; restrictive assumptions; two independent
parts; no experiment; length. See `Submission-Checklist.md`.
