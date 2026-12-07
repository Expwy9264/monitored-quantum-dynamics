# Changes Diff — v3.0.1 to v3.0.2

**From:** v3.0.1 (`PRXQuantum-Final/`, 43 pp)
**To:** v3.0.2 (`PRXQuantum-Submission-Final/`, 44 pp)
**Date:** 7 December 2026

This file records the final submission revision. The semantic table is the authoritative change
list. The two formulas quoted by the review were **not** present in v3.0.1; the baseline already
had the correct forms. The changes below add explicit derivations, boundary assertions, and the
v3.0.2 URLs. No formula, theorem statement, constant, or numerical value changed.

## 1. Semantic change table

| # | Change | File | Reason |
|---|---|---|---|
| 1 | Explicit derivation of \(F=\eta[r\ket0\bra0+(1-r)\ket1\bra1]\) | `sec-general.tex` | show the two flag probabilities are \(\eta r\) and \(\eta(1-r)\); the reported \(\eta r\ldots+(1-r)\ldots\) is not in the baseline |
| 2 | Boundary values \(g(0)=\eta r\), \(g(1)=\eta(1-r)\), \(g(0)=g(1)=\eta/2\) at \(r=1/2\) | `sec-general.tex` | check the jump criterion |
| 3 | Explicit conditional-amplitude derivation \(H/(s\sqrt L)\) | `sec-dark.tex` | normalization \(|\langle k|y\rangle|=L^{-1/2}\), \(\|v\|\ge1/H\); the reported \(H/(sL)\) is not in the baseline |
| 4 | \(m+1\) truncation sentence | `sec-dark.tex` | complete the conditional energy upper bound |
| 5 | Eq. (12)/Theorem 4.2 P0 records | `supplement.tex` | audit trail |
| 6 | v3.0.2 URLs and archive name | `sec-scope.tex`, `references.bib`, `supplement.tex` | final release |
| 7 | Eq. (12) boundary assertions | `instrument_rates.py` | reproducible check of \(r=0,0.2,0.5\), \(e=0,1\) |
| 8 | Reproduction version notes | `RUN-INSTRUCTIONS.md`, `README-reproduction.txt` | v3.0.2 |

## 2. File hashes

| File | v3.0.1 SHA-256 | v3.0.2 SHA-256 |
|---|---|---|
| `manuscript/sec-general.tex` | `b9a4a9fcb506b222ba7a64a0c7205af4aeee92da05c081713d9e92a37bf223d2` | `da3c7af7aef394cd2372f46a6c572fbf39ebadf5840e830c06229cee39465cc3` |
| `manuscript/sec-dark.tex` | `609057787f4fcfc48311777ea140385a4587b89927fc7188a758c857cbe628c9` | `ef229b907127e9438033379c5bd804377e63013288c36667576fc0534d972821` |
| `manuscript/supplement.tex` | `266fc9362e7c42d2acbf1f1aace6bcd67587118d5a149488ebcbef3768ab3234` | `acacbdaeb8eb260b061d5af79f6fc1f93088ba384b37c12c6df861e4591bb51e` |
| `manuscript/sec-scope.tex` | `89c12e9d54b0053e5d349ad65c5988d3f4f57a44a94cce4142d95b346346958e` | `0b118cbd4a473ca6246a75860d39bdc3745e4584b0b07bad51711743afe5b6ef` |
| `manuscript/references.bib` | `2d10af27cf570c429cd89a686926f2c5689cadc65b9936d8dbde829a2883ff8a` | `9b42f13110e1654cbe91089ffd9a922d85aa40ee01dd09b864d0e3164b16f0f8` |
| `reproduction-code/instrument_rates.py` | `1841d2e9471d721cb90d3f20b3ea6184e435356540cee8bd257d968ae0c0b467` | `3ea448203ca04c29a267a5f78d7db9f7c8a8daf57309619ff0be8004aa5791ab` |
| `reproduction-code/RUN-INSTRUCTIONS.md` | `79d456c799e6d601b496b566e07bd0e8d9186c170346ccb0789e01b724554d40` | `19c3d727efe2b749825d89e043a8355f10fa2fcefad612d76f91229bb34f8c19` |
| `reproduction-code/README-reproduction.txt` | `908ca846c93f8e21fc00ade6fab5587d84da1c68f0824a0279cfdedaf1f65e09` | `4e98e271ae20d83216709f9c020f618bcedc18e380b510c12ede13d73ad34d88` |

## 3. Unified diff

### `manuscript/sec-general.tex`

```diff
--- v3.0.1/manuscript/sec-general.tex
+++ v3.0.2/manuscript/sec-general.tex
@@ -255,12 +255,22 @@
 signal input was in its excited component and the output is in the ground state. Following a
 detected exchange, flip the signal to restore its original occupation or skip this operation, with
 probabilities given by the hidden mark law. Conditional on the public flag, the signal's final
-occupation reads the mark exactly. For both recovery branches the effect is
+occupation reads the mark exactly.
+
+To derive the opportunity effect, condition on the bath initial state. The flag \(1\to0\) requires
+an initially excited bath and a successful swap, hence has probability \(\eta r\); on this flag the
+signal input is projected onto \(\ket0\bra0\). The flag \(0\to1\) requires an initially ground bath
+and a successful swap, hence has probability \(\eta(1-r)\); on this flag the signal input is
+projected onto \(\ket1\bra1\). Therefore
 \begin{equation}\label{eq:collision}
- F=\eta\big[r\ket0\bra0+(1-r)\ket1\bra1\big],
+ F=\eta r\ket0\bra0+\eta(1-r)\ket1\bra1
+ =\eta\big[r\ket0\bra0+(1-r)\ket1\bra1\big],
  \qquad g(e)=\eta[r+(1-2r)e].
 \end{equation}
-Thus $0<r<1/2$ activates the jump for distinct common-support fault laws. At $r=1/2$ the ground and
+The factor \(\eta\) multiplies both terms: the flag probabilities are \(\eta r\) and
+\(\eta(1-r)\), not \(\eta r\) and \(1-r\). In particular \(g(0)=\eta r\),
+\(g(1)=\eta(1-r)\), and \(g(0)=g(1)=\eta/2\) at \(r=1/2\). Thus $0<r<1/2$ activates the jump for
+distinct common-support fault laws. At $r=1/2$ the ground and
 peak opportunity rates coincide. Cooling the bath to $r=0$ removes the jump and gives
 $\gamma(E)=\eta E\min_iD_i+O(E^2)$. Here $E$ is measured in units of the signal qubit gap. The
 model requires fresh bath preparation, measurement of its occupation, controlled exchange, and
```

### `manuscript/sec-dark.tex`

```diff
--- v3.0.1/manuscript/sec-dark.tex
+++ v3.0.2/manuscript/sec-dark.tex
@@ -182,9 +182,19 @@
 dimension argument gives energy at most $m+1$. Alternatively take
 $y=L^{-1/2}\sum_{k<L}\ket k$, and let $\phi$ be the normalization of $(B_\psi^\dagger)^{-1}y$.
 This vector lies in the first $L$ levels, because $B_\psi^\dagger$ restricts to an invertible
-finite upper triangle there. Its pre-normalization norm is at least $1/H$, and
-$\|B_\psi\ket k\|\ge s$. Hence every conditional amplitude is at most $H/(s\sqrt L)$. Taking
-$L=\lceil(H/(s\epsilon))^2\rceil$ proves the second rate. The fixed-input minimum is attained:
+finite upper triangle there. Let \(v=(B_\psi^\dagger)^{-1}y\), so \(\phi=v/\|v\|\). Since
+\(\|y\|=1\) and \(y=L^{-1/2}\sum_{k<L}\ket k\), we have
+\(|\bra k y\rangle|=L^{-1/2}\). From
+\(1=\|y\|=\|B_\psi^\dagger v\|\le H\|v\|\), we get \(\|v\|\ge1/H\). Therefore
+\begin{equation}\label{eq:cond-amp}
+ |\bra\phi B_\psi\ket k|
+ =\frac{|\bra k y\rangle|}{\|v\|}
+ \le\frac{H}{\sqrt L}.
+\end{equation}
+Dividing by \(\|B_\psi\ket k\|\ge s\) gives \(H/(s\sqrt L)\). Taking
+\(L=\lceil(H/(s\epsilon))^2\rceil\) makes this at most \(\epsilon\), and the readout energy is at
+most \(L\). If \(L>m+1\), truncate at \(m+1\); the energy is then at most \(m+1\), which is the
+other branch of the minimum. This proves the second rate. The fixed-input minimum is attained:
 there is a finite-energy trial readout, and any minimizing sequence can be confined to a compact
 readout energy sublevel as in Proposition~\ref{prop:compact}. The amplitude constraints are
 continuous for fixed $\psi,m$. For the optimized pair budget the vacuum has input energy zero and
```

### `manuscript/supplement.tex`

```diff
--- v3.0.1/manuscript/supplement.tex
+++ v3.0.2/manuscript/supplement.tex
@@ -7,6 +7,8 @@
 \newtheorem{lemma}{Lemma}
 \newcommand{\E}{\mathbb E}
 \newcommand{\Pp}{\mathbb P}
+\newcommand{\ket}[1]{|#1\rangle}
+\newcommand{\bra}[1]{\langle #1|}
 \title{Supplemental Material: Fixed positive background,\\ finite-use optimization, and reproduction\\
 \large Accompanying \emph{Energy-constrained certification of monitored quantum dynamics}}
 \author{Yue Wang\\[2pt]\small Sichuan University\\[1pt]\small ORCID:
@@ -179,8 +181,8 @@
 \texttt{instrument-rates.csv} and \texttt{positive\_background\_results.csv}; and
 \texttt{RUN-INSTRUCTIONS.md}. The scripts require Python 3 with NumPy, SciPy, and Matplotlib. They
 are deterministic; no random seeds are needed. The figures in the main article are regenerated by
-these scripts. The archive of the v3.0.1 release is available at
-\href{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1}{the v3.0.1
+these scripts. The archive of the v3.0.2 release is available at
+\href{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.2}{the v3.0.2
 release page}. The numerical values are theoretical outputs, not experimental data.
 \end{sloppypar}
 
@@ -210,7 +212,7 @@
 \end{tabular}
 \end{center}
 
-\subsection*{The five P0 checks}
+\subsection*{P0 checks}
 
 \begin{itemize}
 \item \emph{Lemma B.2.} The v2.0.0 proof asserted the uniform \(o(n)\) from a local CLT without
@@ -224,9 +226,15 @@
 \item \emph{Theorem 5.2.} A perspective lemma, a mass lower bound proved for both the original
 problem and the finite LP, and an exact projection lemma replace the previous circular argument.
 The finite LP is exact, not a relaxation.
+\item \emph{Section 2.4.} The opportunity effect is
+\(F=\eta[r\ket0\bra0+(1-r)\ket1\bra1]\). The flags \(1\to0\) and \(0\to1\) have probabilities
+\(\eta r\) and \(\eta(1-r)\), so \(\eta\) multiplies both terms. Equivalently
+\(g(0)=\eta r\), \(g(1)=\eta(1-r)\), and \(g(0)=g(1)=\eta/2\) at \(r=1/2\).
 \item \emph{Theorem 4.2.} The block inverse is now verified explicitly: the domains and ranges of
 \(T,G,D\) are identified, \(T\) is inverted by a finite nilpotent series, \(D\) by a Neumann series,
 and both \(B_\psi R=I\) and \(RB_\psi=I\) are checked. The constants depend only on \(q,c\).
+The conditional-amplitude bound is \(H/(s\sqrt L)\), derived from \(\|v\|\ge1/H\) and
+\(|\langle k|y\rangle|=L^{-1/2}\); if \(L>m+1\), truncation gives the \(m+1\) branch.
 \item \emph{Appendix H.} The fixed-sequence converse uses the split \(V<M^{3/4}\) and
 \(V\ge M^{3/4}\). In the low-variance case, the Hellinger affinity gives
 \(H_M\ge e^{-\sum f}\) and hence
```

### `manuscript/sec-scope.tex`

```diff
--- v3.0.1/manuscript/sec-scope.tex
+++ v3.0.2/manuscript/sec-scope.tex
@@ -100,9 +100,9 @@
 \paragraph{Data availability.}
 \begin{sloppypar}
 No experimental data were used. The Python scripts and numerical data (CSV files) supporting the
-theoretical figures and benchmarks are available in GitHub release v3.0.1 of the project
-repository, \href{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1}{github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1}.
-The release archive is the file \texttt{reproduction-code-and-data-v3.0.1.zip}. The revision's
+theoretical figures and benchmarks are available in GitHub release v3.0.2 of the project
+repository, \href{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.2}{github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.2}.
+The release archive is the file \texttt{reproduction-code-and-data-v3.0.2.zip}. The revision's
 reproduction package, including the verification records described in
 \S\ref{sec:audit-summary}, is included with the submission. The numerical values are theoretical
 outputs, not experimental measurements.
@@ -115,10 +115,11 @@
 The author set the research direction, chose the models and claims, and is responsible for the
 final text. OpenAI Codex (2026; exact build not recorded) assisted with literature searches,
 mathematical checking, numerical scripts, and drafting of the original v1.1.0 manuscript. The
-v2.0.0/v3.0.0 revision and the final mathematical repair reported here used a DeepSeek Harness
-coding agent (DeepSeek Flash model; exact build not recorded; 7 December 2026) for independent
-re-derivation, proof auditing, literature verification, numerical reproduction, and LaTeX editing;
-OpenAI Codex was not used for the final repair. The author specified the checks, reviewed the audit
+v2.0.0/v3.0.0/v3.0.1 revisions and the final v3.0.2 submission revision reported here used a
+DeepSeek Harness coding agent (DeepSeek Flash model; exact build not recorded; 7 December 2026) for
+independent re-derivation, proof auditing, literature verification, numerical reproduction, and
+LaTeX editing; OpenAI Codex was not used for the final submission revision. The author specified
+the checks, reviewed the audit
 records, and is responsible for verifying and approving the final text. The figures were plotted
 with Matplotlib from numerical calculations based on the theoretical models. No experimental data
 or AI image-generation tools were used. The author takes responsibility for the manuscript and its
```

### `manuscript/references.bib`

```diff
--- v3.0.1/manuscript/references.bib
+++ v3.0.2/manuscript/references.bib
@@ -293,7 +293,7 @@
   author = {Wang, Yue},
   title  = {Supplemental Material for ``Energy-constrained certification of monitored quantum dynamics''},
   year   = {2026},
-  note   = {See Supplemental Material at [URL will be inserted by publisher] for the finite-sample linear program, the positive-background benchmarks, and the numerical specification. Numerical code and data are available at \url{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1}}
+  note   = {See Supplemental Material at [URL will be inserted by publisher] for the finite-sample linear program, the positive-background benchmarks, and the numerical specification. Numerical code and data are available at \url{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.2}}
 }
 
 @article{shirokov,
```

### `reproduction-code/instrument_rates.py`

```diff
--- v3.0.1/reproduction-code/instrument_rates.py
+++ v3.0.2/reproduction-code/instrument_rates.py
@@ -76,6 +76,14 @@
     assert right > vacuum
     assert math.isclose(right, at_small_energy, abs_tol=1e-9)
     assert math.isclose(cold / 1e-8, ETA * min(D0, D1), rel_tol=1e-6)
+
+    # Eq. (12) boundary checks: eta multiplies both vacuum and excited effects.
+    assert math.isclose(opportunity(0, 0.5), ETA / 2)
+    assert math.isclose(opportunity(1, 0.5), ETA / 2)
+    assert math.isclose(opportunity(0, 0), 0.0)
+    assert math.isclose(opportunity(1, 0), ETA)
+    assert math.isclose(opportunity(0, 0.20), ETA * 0.20)
+    assert math.isclose(opportunity(1, 0.20), ETA * 0.80)
 
     for energy in (0.10, 0.03, 0.01, 0.003):
         onset = math.ceil((1 - energy) / (ETA * energy))
```

### `reproduction-code/RUN-INSTRUCTIONS.md`

```diff
--- v3.0.1/reproduction-code/RUN-INSTRUCTIONS.md
+++ v3.0.2/reproduction-code/RUN-INSTRUCTIONS.md
@@ -1,9 +1,9 @@
-# RUN INSTRUCTIONS — reproduction package v3.0.1 (PRX Quantum final revision)
+# RUN INSTRUCTIONS — reproduction package v3.0.2 (PRX Quantum final submission)
 
 This directory is based on `reproduction-code-and-data-v1.1.0.zip` and is released as
-`reproduction-code-and-data-v3.0.1.zip` with the final PRX Quantum revision of the paper. The
-numerical results are unchanged from v1.1.0/v2.0.0. Three checking/documentation fixes were
-applied after the earlier numerical audit:
+`reproduction-code-and-data-v3.0.2.zip` with the final PRX Quantum submission of the paper. The
+numerical results are unchanged from v1.1.0/v2.0.0/v3.0.0/v3.0.1. Three checking/documentation
+fixes were applied after the earlier numerical audit:
 
 1. `instrument_rates.py`: the docstring refers to Figure 1 (the collision figure).
 2. `positive_background.py`: prints the vacuum exponent at 9 digits and reports a non-binding
@@ -84,3 +84,7 @@
 repairs the proof of Lemma H.1 in Appendix H (the \(V<M^{4/3}\) low-variance inference in v3.0.0
 was invalid; the final proof uses \(V<M^{3/4}\) and a Hellinger-affinity argument). The scripts and
 CSV values are unchanged.
+
+Version 3.0.2 adds the explicit Eq. (12) derivation and Theorem 4.2 conditional-amplitude
+derivation, and boundary assertions in `instrument_rates.py`. The formulas and all numerical
+values are unchanged.
```

### `reproduction-code/README-reproduction.txt`

```diff
--- v3.0.1/reproduction-code/README-reproduction.txt
+++ v3.0.2/reproduction-code/README-reproduction.txt
@@ -7,3 +7,5 @@
 Version 3.0.0 (PRX Quantum revision): the numerical results and the three fixes are unchanged. The paper and the Supplemental Material were revised; the new Supplementary-Material.pdf includes the verification records. The release is v3.0.0 at https://github.com/Expwy9264/monitored-quantum-dynamics.
 
 Version 3.0.1 (final mathematical repair): the proof of Lemma H.1 in Appendix H is repaired; the theorem statements are unchanged. The low-variance split is now \(V<M^{3/4}\) with a Hellinger-affinity argument; the high-variance case uses Berry--Esseen with error \(M^{-1/8}\). The scripts, CSV values, and figures are unchanged. The release is v3.0.1 at https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1.
+
+Version 3.0.2 (final submission): the explicit Eq. (12) derivation and Theorem 4.2 conditional-amplitude derivation are added; `instrument_rates.py` now checks the r=0, r=0.20, r=0.5 boundaries. The formulas and all numerical values are unchanged. The release is v3.0.2 at https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.2.
```
