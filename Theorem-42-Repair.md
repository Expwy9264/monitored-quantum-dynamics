# Theorem 4.2 Repair — Conditional-Amplitude Upper Bound

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.2 (final submission revision of v3.0.1)
**Date:** 7 December 2026
**Location:** Section 4.2, proof of Theorem 4.2, `sec-dark.tex`
**Status:** **VERIFIED** (the current 43-page baseline already has the correct \(H/(s\sqrt L)\); an
explicit derivation is added, no formula or theorem change is needed)

---

## 1. The reported error

The review report says the conditional-amplitude upper bound was written as

\[
\frac{H}{sL},
\tag{4.2-reported}
\]

whereas the normalization of

\[
y=L^{-1/2}\sum_{k<L}\ket k
\]

gives \(|\langle k|y\rangle|=L^{-1/2}\). The correct intermediate bound is

\[
\boxed{\frac{H}{s\sqrt L}}.
\tag{4.2-correct}
\]

**The current 43-page baseline already has (4.2-correct).** The source line in
`PRXQuantum-Final/manuscript/sec-dark.tex` is

```latex
$\|B_\psi\ket k\|\ge s$. Hence every conditional amplitude is at most $H/(s\sqrt L)$.
```

and the next line uses \(L=\lceil(H/(s\epsilon))^2\rceil\), which is the choice consistent with
the \(\sqrt L\) bound. The form (4.2-reported) is **not present** in the current baseline. If a
review copy shows (4.2-reported), that copy is stale or has a transcription error; the correction
is exactly the square root, which the current source already has.

The proof nevertheless skipped the intermediate normalization step. The final v3.0.2 source adds
the full derivation, so the correctness is auditable without changing the result.

---

## 2. Setting and notation

Let \(B_\psi\) be the amplifier operator, \(P_L\) the projection onto the first \(L\) levels, and
\(s=s(q,c)\) the lower bound from Lemma 4.1:

\[
\|B_\psi^{-1}\|\le\frac1s,
\qquad
\|B_\psi\ket k\|\ge s\quad\text{for every }k.
\tag{4.1}
\]

Also \(\|B_\psi\|\le H=1+J_q\). The conditional amplitude for outcome \(k\) is

\[
\frac{|\langle\phi|B_\psi|k\rangle|}{\|B_\psi|k\rangle\|}.
\tag{4.2}
\]

The goal is a normalized readout state \(\phi\), supported on the first \(L\) levels, making every
conditional amplitude at most \(\epsilon\).

---

## 3. Step-by-step derivation

### 3.1 The vector \(y\)

Define

\[
y=\frac1{\sqrt L}\sum_{k=0}^{L-1}\ket k.
\tag{4.3}
\]

Then

\[
\|y\|^2=\frac1L\sum_{k=0}^{L-1}1=1,
\qquad
|\langle k|y\rangle|=\frac1{\sqrt L}
\quad(0\le k<L).
\tag{4.4}
\]

### 3.2 The pre-normalized vector \(v\)

Let

\[
v=(B_\psi^\dagger)^{-1}y,
\qquad
\phi=\frac{v}{\|v\|}.
\tag{4.5}
\]

Since \(B_\psi^\dagger\) is upper triangular and invertible on the first \(L\) levels, \(v\) and
\(\phi\) are supported on \(0,\ldots,L-1\).

### 3.3 The norm of \(v\)

From \(\|y\|=1\) and \(y=B_\psi^\dagger v\),

\[
1=\|y\|=\|B_\psi^\dagger v\|\le\|B_\psi^\dagger\|\|v\|\le H\|v\|,
\tag{4.6}
\]

hence

\[
\|v\|\ge\frac1H.
\tag{4.7}
\]

### 3.4 The joint amplitude

For \(0\le k<L\),

\[
\langle\phi|B_\psi|k\rangle
=\langle B_\psi^\dagger\phi|k\rangle
=\frac{\langle y|k\rangle}{\|v\|}
=\frac{\langle k|y\rangle}{\|v\|}.
\tag{4.8}
\]

Therefore

\[
|\langle\phi|B_\psi|k\rangle|
=\frac{|\langle k|y\rangle|}{\|v\|}
\le\frac{L^{-1/2}}{1/H}
=\frac{H}{\sqrt L}.
\tag{4.9}
\]

This is the correct intermediate bound. It is \(H/\sqrt L\), not \(H/L\), because
\(|\langle k|y\rangle|=L^{-1/2}\) and \(\|v\|^{-1}\le H\).

### 3.5 Dividing by the column norm

By (4.1),

\[
\|B_\psi\ket k\|\ge s.
\tag{4.10}
\]

Hence the conditional amplitude is at most

\[
\frac{|\langle\phi|B_\psi|k\rangle|}{\|B_\psi\ket k\|}
\le\frac{H/\sqrt L}{s}
=\frac{H}{s\sqrt L}.
\tag{4.11}
\]

This is (4.2-correct).

### 3.6 Choice of \(L\)

Take

\[
L=\left\lceil\left(\frac{H}{s\epsilon}\right)^2\right\rceil.
\tag{4.12}
\]

Then \(\sqrt L\ge H/(s\epsilon)\), so

\[
\frac{H}{s\sqrt L}\le\epsilon.
\tag{4.13}
\]

The readout state \(\phi\) is supported on the first \(L\) levels, so its readout energy is at most
\(L\). This gives the conditional upper bound \(L=O(\epsilon^{-2})\).

---

## 4. The \(m+1\) truncation

The conditional readout has two upper bounds:

1. the dimension argument, which gives energy at most \(m+1\);
2. the \(y\)-construction, which gives energy at most \(L=O(\epsilon^{-2})\).

If \(L>m+1\), truncate the construction at \(m+1\). The energy is then at most \(m+1\), which is
the other branch of the minimum. The amplitude bound \(H/(s\sqrt L)\le\epsilon\) is used only when
\(L\le m+1\); if the target \(\epsilon\) is so small that \(L>m+1\), the \(m+1\) dimension bound is
the relevant one. Therefore

\[
E_{\rm cond}^{\rm upper}
\le\min\{m+1,\,C\epsilon^{-2}\}.
\tag{4.14}
\]

This is exactly the upper half of

\[
E_{\rm cond}=\Theta\bigl(\min\{m+1,\epsilon^{-2}\}\bigr).
\tag{4.15}
\]

---

## 5. Conditional lower bound

The conditional lower bound is unchanged. From

\[
s\le\|P_LB_\psi^\dagger\phi\|+H\|(I-P_L)\phi\|,
\tag{4.16}
\]

the first term is at most \(H\epsilon\sqrt L\) for \(L\le m+1\). Take

\[
L=\min\left\{m+1,\left\lfloor\left(\frac{s}{2H\epsilon}\right)^2\right\rfloor\right\}.
\tag{4.17}
\]

Then the first term is at most \(s/2\), and the energy is at least

\[
L\left(\frac{s}{2H}\right)^2
=C\min\{m+1,\epsilon^{-2}\}.
\tag{4.18}
\]

Together with (4.14), this proves

\[
E_{\rm cond}=\Theta\bigl(\min\{m+1,\epsilon^{-2}\}\bigr).
\tag{4.19}
\]

The \(H/(s\sqrt L)\) correction does **not** change the lower bound; it only fixes the upper-bound
intermediate estimate.

---

## 6. Joint energy

The joint energy bounds are independent of the conditional-amplitude correction:

- **Joint lower:** the first term is at most
  \(\epsilon/\sqrt{(1-e^{-1})p_{L-1}}\) by the ratio bound; take
  \(L=\min\{m+1,K_q(C\epsilon)\}\). The energy is at least
  \(L(s/(2H))^2=C\min\{m+1,\sqrt{\log(1/\epsilon)}\}\).
- **Joint upper:** take \(L=\min\{m+1,K_q(\epsilon/H)\}\) and use the dimension argument; the
  readout energy is at most \(L\). The tested columns with \(k\ge L\) have
  \(\|A^k\psi\|\le Hb_k\le\epsilon\).

The joint frontier remains a two-sided bound of fixed additive width, with order
\(\min\{m+1,\sqrt{\log(1/\epsilon)}\}\). No change.

---

## 7. Lemma 4.1 and constants

The block inverse and the constants are unchanged:

\[
T=\psi_0(I+N),\quad N^{L_0}=0,
\qquad
T^{-1}=\psi_0^{-1}\sum_{j=0}^{L_0-1}(-N)^j,
\tag{4.20}
\]

\[
D=\psi_0I_Q+QK_\psi Q,\quad
\|QK_\psi Q\|_{\rm HS}\le\frac{\sqrt c}{2},
\qquad
\|D^{-1}\|\le\frac{2}{\sqrt c},
\tag{4.21}
\]

\[
G=QK_\psi P,\quad \|G\|\le J_q,
\qquad
B_\psi R=RB_\psi=I,
\qquad
\|B_\psi^{-1}\|\le\frac1s.
\tag{4.22}
\]

The constants \(H,s,U,L_0\) depend only on \(q,c\), not on \(m\) or \(\epsilon\).

---

## 8. Optimized pair budget

The optimized pair budget uses the two conventions separately. The conditional branch uses
(4.19); the joint branch uses the two-sided bound of §6. The optimization over the pair budget is
unchanged. The abstract/conclusion statements

\[
E_{\rm cond}=\Theta(\min\{m+1,\epsilon^{-2}\}),
\qquad
E_{\rm joint}=\Theta(\min\{m+1,\sqrt{\log(1/\epsilon)}\})
\tag{4.23}
\]

remain correct.

---

## 9. What was changed in the LaTeX

The bound \(H/(s\sqrt L)\) was already in the baseline. The final v3.0.2 source adds the explicit
derivation:

\[
|\langle k|y\rangle|=L^{-1/2},
\qquad
\|v\|\ge1/H,
\qquad
|\langle\phi|B_\psi|k\rangle|
=\frac{|\langle k|y\rangle|}{\|v\|}
\le\frac{H}{\sqrt L},
\]

then divides by \(\|B_\psi|k\rangle\|\ge s\) to obtain \(H/(s\sqrt L)\). It also states the
\(m+1\) truncation explicitly. No theorem statement, constant, or numerical value was changed.

---

## 10. Verdict

- (4.2-reported) is wrong and is not in the current baseline.
- (4.2-correct) is correct, is already in the baseline, and is now derived explicitly.
- \(L=\lceil(H/(s\epsilon))^2\rceil\) makes the bound at most \(\epsilon\).
- The \(m+1\) truncation gives the other branch of the minimum.
- The conditional energy order \(\Theta(\min\{m+1,\epsilon^{-2}\})\) is unchanged.
- The joint bounds are unaffected.

**Status: VERIFIED.**
