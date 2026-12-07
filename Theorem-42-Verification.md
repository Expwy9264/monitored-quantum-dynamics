# Theorem 4.2 Verification — Infinite-Dimensional Operator Inversion

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.1 (final mathematical repair)
**Date:** 7 December 2026
**Location:** §4.2, Lemma 4.1 and Theorem 4.2
**Status:** **VERIFIED** (no change to the theorem statement; the two-sided inverse is explicitly
checked)

---

## 1. Setting

Let \(q\in(0,1)\), \(c\in(0,1]\), and let \(\psi=\sum_{k\ge0}\psi_k\ket k\) be a unit vector with
\(|\psi_0|^2\ge c\). The amplifier operator is

\[
B_\psi=\sum_{\ell\ge0}A_\ell\otimes\ket\ell\bra\ell
\]

on \(\ell^2(\mathbb N)\), where \(A_\ell=S^\ell D_\ell\) and \(D_\ell\) is the diagonal
\(\operatorname{diag}(\sqrt{\binom{k+\ell}{k}}q^{k/2}\sqrt{1-q})_{k\ge0}\). The paper defines

\[
K_\psi=\sum_{\ell\ge0}\psi_\ell A_\ell,
\qquad
B_\psi=I+K_\psi,
\]

and proves \(\|K_\psi\|_{\rm HS}\le J_q<\infty\), \(\|B_\psi\|\le H=1+J_q\).

---

## 2. Block decomposition

Choose \(L_0\ge1\) with

\[
\sum_{k\ge L_0}M_k(q)\le c/4,
\]

where \(M_k(q)\) bounds the squared norm of column \(k\) of \(K_\psi\). Let \(P=P_{L_0}\),
\(Q=I-P\). Since \(B_\psi\) is upper triangular,

\[
B_\psi=
\begin{pmatrix}
T&0\\
G&D
\end{pmatrix},
\qquad
T=PB_\psi P,\quad
G=QB_\psi P,\quad
D=QB_\psi Q.
\tag{4.1}
\]

**Domains and ranges.**

- \(T:\mathbb C^{L_0}\to\mathbb C^{L_0}\) is a finite matrix.
- \(G:\mathbb C^{L_0}\to Q\ell^2\) is bounded.
- \(D:Q\ell^2\to Q\ell^2\) is bounded.
- The block form is with respect to \(\ell^2=P\ell^2\oplus Q\ell^2\).
- The upper-right block \(PB_\psi Q=0\) by triangularity.

---

## 3. The three blocks

### 3.1 \(T\)

\[
T=\psi_0(I+N),
\qquad
N=\frac{PK_\psi P}{\psi_0}.
\]

\(N\) is strictly upper triangular on the \(L_0\)-dimensional space, so \(N^{L_0}=0\). Therefore

\[
T^{-1}=\psi_0^{-1}\sum_{j=0}^{L_0-1}(-N)^j,
\qquad
\|T^{-1}\|\le U:=c^{-1/2}\sum_{j=0}^{L_0-1}\Bigl(\frac{J_q}{\sqrt c}\Bigr)^j.
\tag{4.2}
\]

The bound uses \(\|N\|\le\|K_\psi\|/|\psi_0|\le J_q/\sqrt c\) and \(|\psi_0|\ge\sqrt c\).

### 3.2 \(D\)

\[
D=\psi_0I_Q+QK_\psi Q.
\]

By the definition of \(M_k(q)\),

\[
\|QK_\psi Q\|_{\rm HS}
\le\Bigl(\sum_{k\ge L_0}M_k(q)\Bigr)^{1/2}
\le\frac{\sqrt c}{2}.
\tag{4.3}
\]

Hence

\[
\Bigl\|\frac{QK_\psi Q}{\psi_0}\Bigr\|\le\frac12,
\]

and the Neumann series

\[
D^{-1}=\psi_0^{-1}\sum_{j\ge0}\Bigl(-\frac{QK_\psi Q}{\psi_0}\Bigr)^j
\tag{4.4}
\]

converges in operator norm, with

\[
\|D^{-1}\|\le\frac{1}{\sqrt c}\sum_{j\ge0}2^{-j}=\frac{2}{\sqrt c}.
\tag{4.5}
\]

### 3.3 \(G\)

\[
G=QK_\psi P,
\qquad
\|G\|\le\|K_\psi\|_{\rm HS}\le J_q.
\tag{4.6}
\]

---

## 4. Block inverse and two-sided verification

Define

\[
R=
\begin{pmatrix}
T^{-1}&0\\
-D^{-1}GT^{-1}&D^{-1}
\end{pmatrix}.
\tag{4.7}
\]

All blocks are bounded, so \(R\) is bounded on \(\ell^2\).

**Left inverse:**

\[
B_\psi R=
\begin{pmatrix}
TT^{-1}&0\\
GT^{-1}-DD^{-1}GT^{-1}&DD^{-1}
\end{pmatrix}
=
\begin{pmatrix}
I&0\\
0&I
\end{pmatrix}=I.
\tag{4.8}
\]

**Right inverse:**

\[
RB_\psi=
\begin{pmatrix}
T^{-1}T&0\\
-D^{-1}GT^{-1}T+D^{-1}G&D^{-1}D
\end{pmatrix}
=
\begin{pmatrix}
I&0\\
0&I
\end{pmatrix}=I.
\tag{4.9}
\]

The identities hold on finite sequences. Finite sequences are dense in \(\ell^2\), and both
\(B_\psi\) and \(R\) are bounded, so the identities extend to all of \(\ell^2\). Therefore
\(B_\psi\) is invertible with two-sided inverse \(R=B_\psi^{-1}\).

**Norm bound:**

\[
\|B_\psi^{-1}\|
\le\|T^{-1}\|+\|D^{-1}\|\|G\|\|T^{-1}\|+\|D^{-1}\|
\le U+\frac{2J_qU}{\sqrt c}+\frac{2}{\sqrt c}
=:\frac1s.
\tag{4.10}
\]

The constants \(U,s\) depend only on \(q,c\). In particular, they do not depend on the horizon
\(m\) or the tolerance \(\epsilon\).

---

## 5. Energy bounds

From \(\|B_\psi^{-1}\|\le1/s\),

\[
\|B_\psi^\dagger\phi\|\ge s\|\phi\|
\tag{4.11}
\]

for every unit \(\phi\). For each \(L\ge1\), triangularity gives

\[
\|(I-P_L)B_\psi^\dagger\phi\|\le H\|(I-P_L)\phi\|.
\tag{4.12}
\]

Hence

\[
s\le\|P_LB_\psi^\dagger\phi\|+H\|(I-P_L)\phi\|.
\tag{4.13}
\]

### 5.1 Conditional tests

The first term is at most \(H\epsilon\sqrt L\) for \(L\le m+1\). Take

\[
L=\min\Bigl\{m+1,\Bigl\lfloor\Bigl(\frac{s}{2H\epsilon}\Bigr)^2\Bigr\rfloor\Bigr\}.
\tag{4.14}
\]

Then the first term is at most \(s/2\), so the energy is at least

\[
L\Bigl(\frac{s}{2H}\Bigr)^2
=
C\min\{m+1,\epsilon^{-2}\}.
\tag{4.15}
\]

### 5.2 Joint tests

The first term is at most

\[
\frac{\epsilon}{\sqrt{(1-e^{-1})p_{L-1}}}
\tag{4.16}
\]

by the ratio bound. Take

\[
L=\min\{m+1,K_q(C\epsilon)\},
\qquad
C\ge\frac{2}{s\sqrt{1-e^{-1}}}.
\tag{4.17}
\]

Then the first term is at most \(s/2\), and the energy is at least

\[
L\Bigl(\frac{s}{2H}\Bigr)^2
=
C'\min\{m+1,\sqrt{\log(1/\epsilon)}\}.
\tag{4.18}
\]

### 5.3 Upper bounds

For the joint upper bound, choose

\[
L=\min\{m+1,K_q(\epsilon/H)\}
\tag{4.19}
\]

and a unit vector supported on \(0,\ldots,L\) orthogonal to the first \(L\) columns; such a vector
exists by dimension counting. All tested columns with \(k\ge L\) have
\(\|A^k\psi\|\le Hb_k\le\epsilon\), and the readout energy is at most \(L\). For the conditional
upper bound, the same dimension argument gives energy at most \(m+1\); alternatively, the
normalized \((B_\psi^\dagger)^{-1}y\) construction with
\(L=\lceil(H/(s\epsilon))^2\rceil\) gives the \(\epsilon^{-2}\) rate.

The joint frontier is therefore a two-sided bound of fixed additive width; the conditional
frontier is exact. The orders are \(\min\{m+1,\epsilon^{-2}\}\) and
\(\min\{m+1,\sqrt{\log(1/\epsilon)}\}\), uniformly in the horizon for fixed \(q,c\).

---

## 6. Dependence on \(q,c\)

- \(J_q=(1+\sum_{k\ge1}M_k(q))^{1/2}<\infty\).
- \(L_0\) is chosen from \(\sum_{k\ge L_0}M_k(q)\le c/4\).
- \(U,s\) depend on \(q,c\) through \(J_q,L_0,c\).
- As \(q\uparrow1\), \(J_q\) grows and \(L_0\) grows like \(1/|\log q|\); the order statement is
  **not** uniform in \(q\). It is uniform in \(m\) and \(\epsilon\) for fixed \(q,c\). The paper
  states this explicitly.
- No step hides a dependence on \(m\) or on the tolerance beyond the stated \(L\).

---

## 7. Verdict

The block decomposition is correct; the domains and ranges are identified; the finite nilpotent
inverse and the Neumann series converge; the block inverse is explicitly verified on both sides;
the norm bound depends only on \(q,c\); the conditional and joint energy orders are correct.

**Status: VERIFIED.** No change to the theorem statement. The v3.0.0 proof already contained the
two-sided inverse; the final version retains it and records the verification explicitly.
