# Lemma H.1 Repair — Uniform Fixed-Sequence Lower Bound

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.1 (final mathematical repair of v3.0.0)
**Date:** 7 December 2026
**Location:** Appendix H, Lemma H.1, equations (112)–(116) of v3.0.0
**Status:** **VERIFIED** (the theorem statements are unchanged; the proof is repaired)

---

## 1. What the lemma says

For every deterministic sequence \(e_1,\ldots,e_M\in[0,B]\), the optimal equal-prior sum error
\(R_M(e_1,\ldots,e_M)\) of the \(M\)-round experiment satisfies

\[
R_M(e_1,\ldots,e_M)\ge \exp\!\Big(-\sum_{t=1}^M f(e_t)-o(M)\Big),
\tag{H.1}
\]

where the \(o(M)\) is uniform over all sequences as \(M\to\infty\). Here

\[
a_t=g(e_t),\qquad
f(e)=C_{g(e)}(s_\ast),\qquad
C_a(s)=-\log\!\big(1-a+aR(s)\big),\qquad
R(s)=\sum_b\mu_0(b)^{1-s}\mu_1(b)^s,
\]

and \(s_\ast\) is the unique zero of \(R'(s)\), equivalently the common maximizer of every
\(C_a\) on \([0,1]\).

The lemma is the fixed-sequence converse input to Theorem H.1. It does **not** by itself assert
that \(\widehat f(E)\) is the best schedule exponent; that is Theorem H.1.

---

## 2. The v3.0.0 error

The v3.0.0 proof split at \(V=M^{4/3}\), where

\[
V=\sum_{t=1}^M\sigma_t^2,\qquad
\sigma_t^2=-C_{a_t}''(s_\ast).
\]

In the low-variance case \(V<M^{4/3}\), it used the inequality
\(\sum_t f(e_t)\le c_2V\) and concluded

\[
\sum_t f(e_t)\le c_2V<c_2M^{4/3}=o(M).
\]

**This is false.** \(M^{4/3}/M=M^{1/3}\to\infty\), so \(c_2M^{4/3}\) is **not** \(o(M)\). The
bound \(V<M^{4/3}\) allows \(V\) of order \(M\) (or \(M^{1.3}\)), and then \(\sum_t f(e_t)\) is not
necessarily \(o(M)\). The subsequent "trivial bound" \(R_M\ge e^{-\sum_t f(e_t)-o(M)}\) was
therefore not justified in that case.

The high-variance side was correct for \(V\ge M^{4/3}\), but it cannot compensate for the
unproved low-variance side. The conclusion (H.1) is true; the v3.0.0 proof was incomplete.

---

## 3. The repaired proof

### 3.1 Split

Use the dichotomy

\[
V<M^{3/4}
\qquad\text{or}\qquad
V\ge M^{3/4}.
\]

The two cases are exhaustive. The exponent \(3/4\) is chosen because it satisfies both

\[
\frac{3}{4}<1
\quad\text{(so the low-variance exponent is \(o(M)\))}
\]

and

\[
1-\frac{3}{2}\cdot\frac{3}{4}=-\frac18<0
\quad\text{(so the Berry--Esseen error is \(o(1)\))}.
\]

More generally, any \(\alpha\in(2/3,1)\) works; \(3/4\) is a convenient choice.

### 3.2 Low-variance case \(V<M^{3/4}\)

From \(f(a_t)\le c_2\sigma_t^2\),

\[
\sum_{t=1}^M f(e_t)\le c_2V<c_2M^{3/4}=o(M).
\tag{H.2}
\]

Let \(P_0,P_1\) be the two \(M\)-round transcript laws and let

\[
H_M=\sum_\omega\sqrt{P_0(\omega)P_1(\omega)}
\]

be their Hellinger affinity. By the erasure structure,

\[
H_M=\mathbb E_0[e^{L_M/2}]
=\prod_{t=1}^M\bigl(1-a_t+a_tR(1/2)\bigr)
=\exp\!\Big(-\sum_{t=1}^M C_{a_t}(1/2)\Big).
\tag{H.3}
\]

Since \(s_\ast\) maximizes every \(C_{a_t}\),

\[
C_{a_t}(1/2)\le C_{a_t}(s_\ast)=f(e_t),
\]

hence

\[
H_M\ge \exp\!\Big(-\sum_{t=1}^M f(e_t)\Big).
\tag{H.4}
\]

The optimal equal-prior sum error is

\[
R_M=1-\operatorname{TV}(P_0,P_1).
\]

The standard Hellinger bound gives

\[
\operatorname{TV}(P_0,P_1)\le\sqrt{1-H_M^2},
\]

and \(1-\sqrt{1-x}\ge x/2\) for \(0\le x\le1\). Therefore

\[
R_M\ge 1-\sqrt{1-H_M^2}\ge \frac12 H_M^2
\ge \frac12\exp\!\Big(-2\sum_{t=1}^M f(e_t)\Big).
\tag{H.5}
\]

Because \(\sum_t f(e_t)=o(M)\), the factor \(2\) and the constant \(1/2\) are absorbed in the
\(o(M)\):

\[
R_M\ge \exp\!\Big(-\sum_{t=1}^M f(e_t)-o(M)\Big).
\tag{H.6}
\]

This is (H.1) in the low-variance case. **No tilted CLT and no change of measure are used here**;
the bound is a direct consequence of the Hellinger affinity and is valid for every sequence.

### 3.3 High-variance case \(V\ge M^{3/4}\)

Let \(Q_\ast\) be the product tilted law with one-step density
\(e^{s_\ast X_t+C_{a_t}(s_\ast)}\). Because

\[
C_a'(s)=-\frac{aR'(s)}{1-a+aR(s)},
\]

the stationary point is the zero of \(R'(s)\), independent of \(a\); \(s_\ast\) is that point.
Hence

\[
\mathbb E_\ast X_t=-C_{a_t}'(s_\ast)=0,
\qquad
\sigma_t^2=\mathbb E_\ast X_t^2=-C_{a_t}''(s_\ast),
\]

and the \(X_t\) are independent under \(Q_\ast\) with total variance \(V\). The variables are
bounded by \(M_0=\max_b|\log(\mu_1(b)/\mu_0(b))|<\infty\).

The Berry--Esseen theorem for independent bounded variables gives

\[
\sup_{x\in\mathbb R}\Bigl|\mathbb P_\ast\Bigl\{\frac{L_M}{\sqrt V}\le x\Bigr\}-\Phi(x)\Bigr|
\le \frac{C_{\rm BE}\sum_t\mathbb E_\ast|X_t|^3}{V^{3/2}}
\le \frac{C_{\rm BE}M_0^3M}{V^{3/2}}
\le C_{\rm BE}M_0^3M^{-1/8}.
\tag{H.7}
\]

The constant \(C_{\rm BE}\) is absolute; \(M_0\) and the variance bounds depend only on the two
mark laws. For

\[
\Delta_M=\sqrt{V\log M},
\]

the standardized window is \([0,\Delta_M/\sqrt V]=[0,\log M]\), so

\[
\mathbb P_\ast\{L_M\in[0,\Delta_M]\}
\ge \Phi(\log M)-\Phi(0)-2C_{\rm BE}M_0^3M^{-1/8}
\ge \frac13
\tag{H.8}
\]

for all sufficiently large \(M\), uniformly in the sequence. On this event,
\(\min\{1,e^{L_M}\}=1\) and \(e^{-s_\ast L_M}\ge e^{-s_\ast\Delta_M}\). The change of measure
gives

\[
\begin{aligned}
R_M
&\ge \mathbb E_0[\min\{1,e^{L_M}\}]\\
&=e^{-\sum_t f(e_t)}\mathbb E_\ast\bigl[e^{-s_\ast L_M}\min\{1,e^{L_M}\}\bigr]\\
&\ge \frac13\exp\!\Big(-\sum_t f(e_t)-s_\ast\Delta_M\Big).
\end{aligned}
\tag{H.9}
\]

Finally,

\[
V\le M\max_t\sigma_t^2\le c_2a_\star M,
\]

so

\[
\Delta_M\le\sqrt{c_2a_\star M}\log M=o(M),
\tag{H.10}
\]

uniformly in the sequence. This proves (H.1) in the high-variance case.

### 3.4 Synthesis

The two cases cover all \(V\). In both,

\[
R_M\ge \exp\!\Big(-\sum_t f(e_t)-o(M)\Big).
\]

The constants \(c_2,M_0,C_{\rm BE},a_\star\) depend only on the two mark laws, not on \(M\) or the
sequence. This proves Lemma H.1.

---

## 4. The ten requested checks

| # | Check | Result |
|---|---|---|
| 1 | Are the two cases exhaustive? | **Yes.** \(V<M^{3/4}\) or \(V\ge M^{3/4}\). |
| 2 | Is the low-variance Hellinger bound strict? | **Yes.** \(R_M=1-\mathrm{TV}\ge1-\sqrt{1-H_M^2}\ge H_M^2/2\), with \(H_M\ge e^{-\sum f}\). The factor \(2\) is absorbed because \(\sum f=o(M)\). |
| 3 | Is Berry--Esseen uniform over all allowed deterministic sequences? | **Yes.** Independent bounded variables, \(|X_t|\le M_0\), \(\sum\mathbb E|X_t|^3\le M_0^3M\), \(V\ge M^{3/4}\), so the error is \(\le C_{\rm BE}M_0^3M^{-1/8}\), independent of the sequence. |
| 4 | Do the tilted variables always have zero mean? | **Yes.** \(C_a'(s)\propto-R'(s)\), whose zero \(s_\ast\) is independent of \(a\). Hence \(\mathbb E_\ast X_t=-C_{a_t}'(s_\ast)=0\) for every \(t\). |
| 5 | Are the variance bounds uniform? | **Yes.** \(f(a)\le c_2\sigma^2(a)\) and \(\sigma^2(a)\le c_2a\) for all \(a\in[0,a_\star]\), with constants depending only on \(\mu_0,\mu_1\); \(V\le c_2a_\star M\). |
| 6 | Does the window event have a uniform positive probability? | **Yes.** \(\mathbb P_\ast\{L_M\in[0,\Delta_M]\}\ge\Phi(\log M)-\Phi(0)-2C_{\rm BE}M_0^3M^{-1/8}\ge1/3\) for large \(M\). |
| 7 | Is \(\Delta_M\) dimensionally correct? | **Yes.** \(X_t\) and \(L_M\) are log-likelihood ratios (dimensionless); \(V\) is a variance; \(\sqrt{V\log M}\) has the same dimension as \(L_M\). |
| 8 | Is the change-of-measure formula correct? | **Yes.** \(dQ_\ast/dP_0=e^{s_\ast L_M+\sum_t C_{a_t}(s_\ast)}=e^{s_\ast L_M+\sum_t f(e_t)}\), so \(R_M=e^{-\sum f}\mathbb E_\ast[e^{-s_\ast L_M}\min\{1,e^{L_M}\}]\). |
| 9 | Are all \(o(M)\) terms uniform over sequences? | **Yes.** Low case: \(c_2M^{3/4}\). High case: \(\sqrt{c_2a_\star M}\log M\), and the Berry--Esseen error only affects the constant \(1/3\). Both are uniform. |
| 10 | Is there a simpler proof? | The low-variance Hellinger argument is simpler than a local CLT. The high-variance Berry--Esseen window is still needed for a uniform positive-probability event. No additional lattice/atom assumption is required. |

---

## 5. Edge cases

- **\(V=0\).** Then \(H_M=1\), \(R_M\ge1/2\), and \(\sum f=0\); (H.1) holds.
- **Some \(a_t=0\).** Then \(X_t=0\), \(C_{a_t}\equiv0\), \(f(e_t)=0\); the identities remain valid.
- **Small \(M\).** The lemma is asymptotic; the \(o(M)\) statement is for \(M\ge M_0\) with \(M_0\)
  depending only on the laws.
- **\(s_\ast\) at the boundary.** With common finite support and positive entries, \(D_0,D_1\) are
  finite and \(R'(0)<0<R'(1)\), so \(s_\ast\in(0,1)\).
- **\(R''(s_\ast)>0\).** \(R\) is a sum of exponentials, hence strictly convex; its unique minimizer
  \(s_\ast\) satisfies \(R''(s_\ast)>0\). This is the correct sign (the v3.0.0 draft had the
  opposite sign in an intermediate Taylor expansion; the final text uses the correct sign).
- **No new assumptions.** The proof uses only Assumptions 2.1–2.4, distinct common-support laws,
  and \(a_\star>0\), all already in Theorem 2.2.

---

## 6. Conclusion

The v3.0.0 low-variance inference was invalid. The repaired proof uses

\[
V<M^{3/4}\ \Longrightarrow\ \sum_t f(e_t)=o(M)
\]

and a Hellinger-affinity bound in the low-variance case, and

\[
V\ge M^{3/4}\ \Longrightarrow\
\text{Berry--Esseen error }O(M^{-1/8}),\quad
\Delta_M=o(M)
\]

in the high-variance case. The conclusion (H.1) is unchanged and is now proved uniformly over all
deterministic sequences.

**Status: VERIFIED.**
