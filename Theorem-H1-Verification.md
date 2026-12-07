# Theorem H.1 Verification — Preselected-Schedule Benchmark

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.1 (final mathematical repair)
**Date:** 7 December 2026
**Location:** Appendix H, Theorem H.1
**Status:** **VERIFIED** (the theorem statement is unchanged; the proof is re-verified after the
Lemma H.1 repair)

---

## 1. Statement

A **preselected schedule** is a random seed \(S\), independent of the hypothesis, together with
functions \(e_1(S),\ldots,e_M(S)\in[0,B]\). The seed is known to the decision rule, but no action
depends on the observations. The per-round budget is

\[
\mathbb E_S e_t(S)\le E\qquad(1\le t\le M).
\tag{H.11}
\]

Define

\[
f(e)=C_{g(e)}(s_\ast),
\qquad
\widehat f(E)
=
\sup\Bigl\{
\sum_{j=1}^r\lambda_jf(e_j):
r<\infty,\ \lambda_j\ge0,\ \sum_j\lambda_j=1,\ \sum_j\lambda_je_j=E
\Bigr\}.
\tag{H.12}
\]

**Theorem H.1.** The best exponent achievable by a preselected schedule satisfying (H.11) is
\(\widehat f(E)\). Consequently, for \(E>0\) with \(0<g(E)<a_\star\), the adaptive exponent
\(\min\{\Gamma_0(E),\Gamma_1(E)\}\) is strictly larger than the best preselected-schedule exponent.

---

## 2. Converse

Fix a random schedule. Conditional on a seed \(s\), Lemma H.1 gives

\[
R_M(s)\ge\exp\!\Big(-\sum_{t=1}^M f(e_t(s))-o(M)\Big),
\tag{H.13}
\]

uniformly in \(s\). The average error is

\[
R_M=\sum_s p_sR_M(s)
\ge\sum_s p_s\exp\!\Big(-\sum_t f(e_t(s))-o(M)\Big).
\tag{H.14}
\]

Jensen for the convex exponential gives

\[
\sum_s p_s\exp\!\Big(-\sum_t f(e_t(s))\Big)
\ge
\exp\!\Big(-\sum_s p_s\sum_t f(e_t(s))\Big).
\tag{H.15}
\]

Define

\[
f_{\rm seq}(s)=\frac1M\sum_{t=1}^M f(e_t(s)),
\qquad
\bar e(s)=\frac1M\sum_{t=1}^M e_t(s).
\tag{H.16}
\]

The uniform mixture over the \(M\) rounds has average \(\bar e(s)\), so by the definition of the
envelope,

\[
f_{\rm seq}(s)\le\widehat f(\bar e(s)).
\tag{H.17}
\]

Since \(\widehat f\) is concave and nondecreasing,

\[
\sum_s p_s\widehat f(\bar e(s))
\le
\widehat f\Bigl(\sum_s p_s\bar e(s)\Bigr)
\le
\widehat f(E),
\tag{H.18}
\]

where the last inequality uses

\[
\sum_s p_s\bar e(s)
=
\frac1M\sum_{t=1}^M\mathbb E_S e_t(S)
\le E.
\tag{H.19}
\]

Therefore

\[
R_M\ge\exp\!\bigl(-M\widehat f(E)-o(M)\bigr).
\tag{H.20}
\]

This is the converse: no preselected schedule can have an error exponent larger than
\(\widehat f(E)\).

**Checks.**

- The \(o(M)\) in (H.13) is uniform over sequences, hence over seeds.
- The Jensen direction is correct: \(\sum p_s e^{-Mf_s}\ge e^{-M\sum p_sf_s}\) because the
  exponential is convex.
- The envelope is evaluated at the **actual** average energy \(\bar e(s)\); the final step uses
  monotonicity and the budget. No total-budget substitution is made.
- The random seed is known to the decision rule; \(R_M(s)\) is the optimal error for that seed, and
  the average is over the seed. This is exactly the schedule class in (H.11).

---

## 3. Achievability

By Lemma H.2, the supremum in (H.12) is attained by a mixture of at most two energies.

### 3.1 Point-mass case

If the maximizer is the point mass at \(E\), use the constant sequence \(e_t=E\). The per-round
budget is \(E\), and the Chernoff bound at \(s_\ast\) gives

\[
R_M\le \mathbb E_0[e^{s_\ast L_M}]
=\exp\!\Big(-\sum_t f(E)\Big)
=\exp\!\bigl(-M\widehat f(E)\bigr).
\tag{H.21}
\]

### 3.2 Two-point case

Otherwise, choose distinct \(e_-<e_+\) and weights \(\lambda_-,\lambda_+>0\) with

\[
\lambda_-e_-+\lambda_+e_+=E,
\qquad
\lambda_-f(e_-)+\lambda_+f(e_+)=\widehat f(E).
\tag{H.22}
\]

For integer \(M\), put

\[
n_-=\lfloor\lambda_-M\rfloor,
\qquad
n_+=M-n_-,
\tag{H.23}
\]

and form a sequence with \(n_-\) copies of \(e_-\) and \(n_+\) copies of \(e_+\). Its average energy
is

\[
E+\frac{\theta(e_+-e_-)}{M}
\]

for some \(\theta\in[0,1)\). If it exceeds \(E\), replace one \(e_+\) by \(e_-\); the excess is at
most \((e_+-e_-)/M\), so one replacement brings the average below \(E\). This changes the average
\(f\) by \(O(1/M)\).

Draw a uniform random cyclic shift \(S\) of the sequence. Then

\[
\mathbb E_S e_t(S)=\frac1M\sum_{t=1}^M e_t(S)\le E
\qquad\text{for every }t,
\tag{H.24}
\]

so the per-round budget (H.11) holds. For each fixed shift, the Chernoff bound at \(s_\ast\) gives

\[
R_M(S)\le\mathbb E_0[e^{s_\ast L_M}]
=\exp\!\Big(-\sum_t C_{g(e_t(S))}(s_\ast)\Big)
=\exp\!\Big(-\sum_t f(e_t(S))\Big)
=\exp\!\bigl(-M\widehat f(E)+o(M)\bigr).
\tag{H.25}
\]

Averaging over \(S\) preserves the bound. This proves attainment.

**Checks.**

- **Two-point time sharing exists:** Lemma H.2 attains the envelope with at most two energies.
- **Integer rounding:** the floor/ceiling error is \(O(1/M)\) in energy and \(O(1/M)\) in average
  \(f\), hence \(O(1)\) in the exponent, which is \(o(M)\).
- **Random cyclic shift:** it makes the marginal at every round equal to the time average, so the
  budget holds per round, not merely on average over rounds.
- **Seed known to the decision rule:** the decision may depend on \(S\); the bound holds for every
  shift and is averaged.
- **Per-round energy:** (H.24) is exactly the schedule budget; no hidden total-budget assumption.

---

## 4. Strict adaptive improvement

Lemma H.2 states

\[
\widehat f(E)\le\min\{\Gamma_0(E),\Gamma_1(E)\},
\tag{H.26}
\]

with strict inequality when \(0<g(E)<a_\star\).

**Why the strictness is not merely pointwise.** The envelope is a supremum over mixtures. The set
of mixtures with mean \(E\) is compact, \(f\) is continuous, and the supremum is attained (Lemma
H.2). At an attained mixture with \(E>0\), at least one component has \(e_j>0\), hence
\(g(e_j)>0\). For that component,

\[
C_{g(e_j)}(s_\ast)<C_{\rm pk},
\qquad
C_{g(e_j)}(s_\ast)<s_\ast g(e_j)D_0,
\qquad
C_{g(e_j)}(s_\ast)<(1-s_\ast)g(e_j)D_1.
\tag{H.27}
\]

Concavity of \(g\) gives \(\sum_j\lambda_jg(e_j)\le g(E)\); the strict inequality at the positive
component survives the sum. Therefore the mixture value is strictly below

\[
\min\{C_{\rm pk},\,s_\ast g(E)D_0,\,(1-s_\ast)g(E)D_1\}
\le\min\{\Gamma_0(E),\Gamma_1(E)\}.
\tag{H.28}
\]

Since the supremum is attained, the strict inequality passes to \(\widehat f(E)\). This covers
**all** time-sharing distributions, not only a fixed positive-energy point.

---

## 5. The four benchmark classes

The paper distinguishes four classes. The theorem compares the adaptive strategy with the
**strongest** preselected benchmark, not merely with the fixed-energy independent probe.

| Class | Best exponent | Relation |
|---|---|---|
| Fixed-energy independent probe, energy \(E\) | \(f(E)=C_{g(E)}(s_\ast)\) | \(\le\widehat f(E)\), because the point mass at \(E\) is admissible |
| Deterministic preselected schedule | \(\le\widehat f(E)\) | average of \(f(e_t)\) over the deterministic sequence; bounded by the envelope |
| Randomized time sharing | \(=\widehat f(E)\) | Theorem H.1 attainment |
| Adaptive, history-dependent | \(=\min\{\Gamma_0(E),\Gamma_1(E)\}\) | Theorem 2.2 |

For \(0<g(E)<a_\star\),

\[
f(E)\le\widehat f(E)<\min\{\Gamma_0(E),\Gamma_1(E)\}.
\tag{H.29}
\]

Hence the adaptive exponent is strictly larger than the fixed-energy, deterministic-schedule, and
randomized-time-sharing benchmarks. The theorem's comparison is with the **strongest** of these,
so it does not substitute the weak fixed-energy comparison for the stronger schedule comparison.

**Boundary cases.**

- \(g(E)=0\): no opportunity; the strict inequality is not claimed.
- \(g(E)=a_\star\): the envelope reaches \(C_{\rm pk}\); the strict inequality is not claimed.
- \(E=0\): the zero-budget value is treated separately in Theorem 2.2; the strict statement is for
  \(E>0\).
- \(a_\star=0\): all exponents are zero; no strict advantage.

---

## 6. Verdict

The theorem statement is unchanged. The proof is re-verified after the Lemma H.1 repair:

- the converse uses the uniform fixed-sequence bound and the correct Jensen direction;
- the attainability handles the point-mass case, integer rounding, the random cyclic shift, and the
  per-round budget;
- the strict advantage is proved for all time-sharing distributions, not just point masses;
- the comparison is with the strongest preselected benchmark, including deterministic schedules
  and randomized time sharing.

**Status: VERIFIED.** No hidden condition or unstated assumption was added. The theorem is not
weakened.
