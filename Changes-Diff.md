# Changes Diff — v3.0.0 to v3.0.1

**From:** v3.0.0 (`PRXQuantum-Final-Revision/`, 43 pp)
**To:** v3.0.1 (`PRXQuantum-Final/`, 43 pp)
**Date:** 7 December 2026

This file records the final mathematical repair. The semantic table is the authoritative change
list; the unified diff below is the line-by-line record for the changed files. The full v2.0.0 →
v3.0.0 history is in `PRXQuantum-Final-Revision/Revision-Diff.md`; this file covers only the
v3.0.0 → v3.0.1 repair.

## 1. Semantic change table

| # | Change | File | Reason |
|---|---|---|---|
| 1 | Lemma H.1 low-variance split changed from \(V<M^{4/3}\) to \(V<M^{3/4}\) | `app-proofs.tex` | the old inference \(\sum f=o(M)\) from \(V<M^{4/3}\) is false |
| 2 | Hellinger-affinity low-variance proof added | `app-proofs.tex` | rigorous \(R_M\ge e^{-\sum f-o(M)}\) without a tilted CLT |
| 3 | Berry–Esseen error changed to \(M^{-1/8}\) | `app-proofs.tex` | \(V\ge M^{3/4}\) gives \(M/V^{3/2}\le M^{-1/8}\) |
| 4 | Theorem H.1 attainment rounding corrected | `app-proofs.tex` | point-mass case; replace one \(e_+\) by \(e_-\) if needed |
| 5 | Independent-probe benchmark direction corrected | `app-proofs.tex` | \(\widehat f(E)\ge f(E)\), not “no larger” |
| 6 | Four benchmark classes stated explicitly | `sec-scope.tex` | distinguish fixed-energy, deterministic, randomized time sharing, adaptive |
| 7 | ORCID added | `manuscript.tex` | author-provided ORCID 0009-0003-9619-2827 |
| 8 | “Energy → Opportunity → Evidence” framing added | `manuscript.tex` | PRX Quantum Introduction |
| 9 | AI Use Disclosure updated | `sec-scope.tex` | Codex v1.1.0; DeepSeek Harness v2/v3 and final repair; no Codex in final repair |
| 10 | URLs and archive name updated to v3.0.1 | `sec-scope.tex`, `references.bib`, `supplement.tex` | final release |
| 11 | Supplement P0-1 record updated | `supplement.tex` | records the H.1 repair |
| 12 | ORCID added to supplement title page | `supplement.tex` | author identification |

## 2. File hashes

| File | v3.0.0 SHA-256 | v3.0.1 SHA-256 |
|---|---|---|
| `app-proofs.tex` | `8b88e4e00ff6b61c51d281878f85339e9ad258e57dec5c58b7887da7b92cc441` | `a737b273a901c6e880b345fd637363ace9b40cacb31f20ef5e09f31842994bdf` |
| `sec-scope.tex` | `e0841c09da469cc949b210b71c8b84bd17e27009a896413b233ed03c769da168` | `89c12e9d54b0053e5d349ad65c5988d3f4f57a44a94cce4142d95b346346958e` |
| `manuscript.tex` | `185c6755636d96d3d0b9c721230ed9612f3108baa1dca3e4099e2e7bedd7eb06` | `25383be990bbf03065e654d6d61a6040645a40117ebc5d3df52ded141befc085` |
| `references.bib` | `aea12cfadbcac17289e58d7245fe0fbe26ff10f765c456cde8f870ee41dbf814` | `2d10af27cf570c429cd89a686926f2c5689cadc65b9936d8dbde829a2883ff8a` |
| `supplement.tex` | `89f8c19d417447ac1ff8a36ce9c2eac17c373f199df5cd42806512c44866dd36` | `266fc9362e7c42d2acbf1f1aace6bcd67587118d5a149488ebcbef3768ab3234` |

## 3. Unified diff

### `app-proofs.tex`

```diff
--- v3.0.0/app-proofs.tex
+++ v3.0.1/app-proofs.tex
@@ -550,11 +550,14 @@
  C_{g(E)}(s_\ast)<\min\{C(s_\ast),s_\ast g(E)D_0\}\le\Gamma_0,
 \end{equation}
 and the same with $(1-s_\ast)$ gives $C_{g(E)}(s_\ast)<\Gamma_1$. The left inequality uses
-$C_{g(E)}(s_\ast)<C(s_\ast)$ and the strict concavity of $C_{g(E)}$. The independent-probe
-benchmark with per-use mean at most $E$ is $C_{g(E)}(s_\ast)$ for a fixed energy; for schedules it
-is the upper concave envelope treated in Appendix~\ref{app:schedule}, which is no larger than
-$C_{g(E)}(s_\ast)$ at the endpoint and is strictly below the adaptive exponent by the same
-argument. Hence the adaptive exponent is strictly larger.
+$C_{g(E)}(s_\ast)<C(s_\ast)$ and the strict concavity of $C_{g(E)}$. The fixed-energy
+independent-probe benchmark with per-use mean at most $E$ is \(C_{g(E)}(s_\ast)\). Deterministic
+preselected schedules have exponents at most $\widehat f(E)$, and randomized time sharing attains
+$\widehat f(E)$; since the point mass at \(E\) is admissible,
+$\widehat f(E)\ge f(E)=C_{g(E)}(s_\ast)$, and
+$\widehat f(E)<\min\{\Gamma_0,\Gamma_1\}$ by
+Lemma~\ref{lem:schedule-envelope}. Hence the adaptive exponent is strictly larger than the
+fixed-energy, deterministic-schedule, and randomized-time-sharing benchmarks.
 
 \paragraph{Logarithmic crossover.}
 The lower bound on the horizon follows from \eqref{eq:crossover-recursion} in the main text: for
@@ -1036,7 +1039,7 @@
 \begin{equation}\label{eq:schedule-lower}
  R_M(e_1,\ldots,e_M)\ge\exp\Big(-\sum_{t=1}^Mf(e_t)-o(M)\Big),
 \end{equation}
-where the $o(M)$ is uniform over all sequences and all $M$.
+where the $o(M)$ is uniform over all sequences as $M\to\infty$.
 \end{lemma}
 
 \begin{proof}
@@ -1072,22 +1075,46 @@
 $[\delta,a_\star]$ both are continuous and $\sigma^2$ is positive, so the inequalities hold with
 constants depending only on the two laws and $\delta$.
 
-If $V<M^{4/3}$, then \eqref{eq:f-sigma} gives
-\begin{equation}
- \sum_tf(e_t)=\sum_tf(a_t)\le c_2V<o(M),
-\end{equation}
-so the trivial bound $R_M\ge e^{-\sum_tf(e_t)-o(M)}$ holds.
-
-If $V\ge M^{4/3}$, the Berry--Esseen theorem for independent bounded variables gives
+If $V<M^{3/4}$, then \eqref{eq:f-sigma} gives
+\begin{equation}
+ \sum_tf(e_t)=\sum_tf(a_t)\le c_2V<c_2M^{3/4}=o(M).
+\end{equation}
+We use the Hellinger affinity of the two $M$-round transcript laws. Let
+\begin{equation}
+ H_M=\sum_\omega\sqrt{P_0(\omega)P_1(\omega)}.
+\end{equation}
+By the erasure structure,
+\begin{equation}
+ H_M=\E_0[e^{L_M/2}]
+ =\prod_{t=1}^M\bigl(1-a_t+a_tR(1/2)\bigr)
+ =\exp\Big(-\sum_{t=1}^MC_{a_t}(1/2)\Big).
+\end{equation}
+Since $s_\ast$ maximizes every $C_{a_t}$, $C_{a_t}(1/2)\le C_{a_t}(s_\ast)=f(e_t)$, hence
+\begin{equation}
+ H_M\ge\exp\Big(-\sum_tf(e_t)\Big).
+\end{equation}
+The optimal sum error is $R_M=1-\mathrm{TV}(P_0,P_1)\ge1-\sqrt{1-H_M^2}\ge\frac12H_M^2$,
+where the first inequality is the standard Hellinger bound and the second uses
+$1-\sqrt{1-x}\ge x/2$ for $0\le x\le1$. Therefore
+\begin{equation}
+ R_M\ge\frac12\exp\Big(-2\sum_tf(e_t)\Big).
+\end{equation}
+Because $\sum_tf(e_t)=o(M)$, the factor \(2\) and the constant \(1/2\) are absorbed in the
+\(o(M)\); hence the right-hand side is at least
+$\exp(-\sum_tf(e_t)-o(M))$ for all sufficiently large $M$, uniformly in the sequence.
+
+If $V\ge M^{3/4}$, the Berry--Esseen theorem for independent bounded variables gives
 \begin{equation}
  \sup_{x\in\mathbb R}\Big|\Pp_\ast\Big\{\frac{L_M}{\sqrt V}\le x\Big\}-\Phi(x)\Big|
  \le\frac{C_{\rm BE}\sum_t\E_\ast|X_t|^3}{V^{3/2}}
  \le\frac{C_{\rm BE}M_0^3M}{V^{3/2}}
- \le\frac{C_{\rm BE}M_0^3}{M}.
+ \le C_{\rm BE}M_0^3M^{-1/8}.
 \end{equation}
 Hence, for $\Delta_M=\sqrt V\log M$,
 \begin{equation}
- \Pp_\ast\{L_M\in[0,\Delta_M]\}\ge\frac13
+ \Pp_\ast\{L_M\in[0,\Delta_M]\}
+ \ge\Phi(\log M)-\Phi(0)-2C_{\rm BE}M_0^3M^{-1/8}
+ \ge\frac13
 \end{equation}
 for all sufficiently large $M$, uniformly in the sequence. On this event,
 $\min\{1,e^{L_M}\}=1$ and $e^{-s_\ast L_M}\ge e^{-s_\ast\Delta_M}$. The change of measure gives
@@ -1114,9 +1141,10 @@
 
 \begin{proof}
 The set $\{(e,y):0\le e\le B,\ 0\le y\le f(e)\}$ is compact; its convex hull is compact, and the
-upper boundary at $e=E$ is the value of the supremum in \eqref{eq:f}. A linear objective over a
-compact convex set in $\mathbb R^2$ attains its maximum at an extreme point, which has at most two
-nonzero weights (Carathéodory). This also shows that $\widehat f$ is concave; it is nondecreasing
+upper boundary at $e=E$ is the value of the supremum in \eqref{eq:f}. The upper boundary of the
+convex hull is concave and piecewise linear; at $e=E$ it is either a point of the graph of $f$ or
+a point on a segment joining two points of the graph. Hence the supremum is attained by a mixture
+of at most two energies. This also shows that $\widehat f$ is concave; it is nondecreasing
 because $f$ is nondecreasing and the energy constraint is relaxed when $E$ increases.
 
 For the bound, use $C_a(s_\ast)\le C_{a_\star}(s_\ast)=C_{\rm pk}$ and, by strict concavity of
@@ -1167,13 +1195,16 @@
 because $\sum_sp_s\bar e(s)=M^{-1}\sum_t\E_S e_t(S)\le E$. Hence
 $R_M\ge\exp(-M\widehat f(E)-o(M))$.
 
-\emph{Attainment.} By Lemma~\ref{lem:schedule-envelope}, choose two energies $e_-,e_+$ and weights
-$\lambda_-,\lambda_+$ with $\lambda_-e_-+\lambda_+e_+=E$ and
-$\lambda_-f(e_-)+\lambda_+f(e_+)=\widehat f(E)$. Build a periodic sequence of length $M$ with
-$\lfloor\lambda_-M\rfloor$ copies of $e_-$ and $\lfloor\lambda_+M\rfloor$ copies of $e_+$, filling
-the remaining rounds with $e_-$ (if $e_-\le E$) or $e_+$ (if $e_+<E$); this only lowers the
-average energy below $E$ and changes the average $f$ by $o(1)$. Draw a uniform random cyclic
-shift $S$ of the sequence. Then $\E_Se_t(S)$ is the time average of the sequence, which is at most
+\emph{Attainment.} If the supremum in \eqref{eq:f} is attained at the point mass at \(E\), use the
+constant sequence \(e_t=E\); the Chernoff bound at \(s_\ast\) gives the claim. Otherwise
+Lemma~\ref{lem:schedule-envelope} gives two distinct energies \(e_-<e_+\) and weights
+\(\lambda_-,\lambda_+>0\) with \(\lambda_-e_-+\lambda_+e_+=E\) and
+\(\lambda_-f(e_-)+\lambda_+f(e_+)=\widehat f(E)\). For integer \(M\), put
+\(n_-=\lfloor\lambda_-M\rfloor\) and \(n_+=M-n_-\), and form a sequence with \(n_-\) copies of
+\(e_-\) and \(n_+\) copies of \(e_+\). If its average energy exceeds \(E\), replace one \(e_+\) by
+\(e_-\); the excess is at most \((e_+-e_-)/M\), so one replacement brings the average below \(E\).
+This changes the average \(f\) by \(O(1/M)\). Draw a uniform random cyclic
+shift \(S\) of the sequence. Then $\E_Se_t(S)$ is the time average of the sequence, which is at most
 $E$ for every $t$. For each fixed shift, the Chernoff bound at the common tilt $s_\ast$ gives
 \begin{equation}
  R_M(S)\le\E_0[e^{s_\ast L_M}]
```

### `sec-scope.tex`

```diff
--- v3.0.0/sec-scope.tex
+++ v3.0.1/sec-scope.tex
@@ -71,7 +71,11 @@
 formulation of Nitinawarat, Atia, and Veeravalli \cite{nitin} or in the adaptive
 channel-discrimination literature \cite{hayashi,salek}. The strict improvement of the adaptive
 exponent over independent probes is budget-induced; it does not contradict the no-advantage
-theorems for unconstrained channel discrimination \cite{hayashi,salek,hirche}. The
+theorems for unconstrained channel discrimination \cite{hayashi,salek,hirche}. The comparison is
+with the strongest preselected benchmark: the constant-energy independent probe, deterministic
+schedules, and randomized time sharing are all included in the envelope \(\widehat f(E)\) of
+Appendix~\ref{app:schedule}, and for \(0<g(E)<a_\star\) the adaptive exponent is strictly larger
+than that envelope. The
 multi-hypothesis theorem is the fixed-horizon, roundwise-budget, instrument-level analogue of the
 region-achievability theorem of Hsu and Wang \cite[Thm.~2]{hsuwang}; it states the scalar minimum
 pairwise exponent, not the full region. The simultaneous-budget principle is therefore prior; the
@@ -96,9 +100,9 @@
 \paragraph{Data availability.}
 \begin{sloppypar}
 No experimental data were used. The Python scripts and numerical data (CSV files) supporting the
-theoretical figures and benchmarks are available in GitHub release v3.0.0 of the project
-repository, \href{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.0}{github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.0}.
-The release archive is the file \texttt{reproduction-code-and-data-v3.0.0.zip}. The revision's
+theoretical figures and benchmarks are available in GitHub release v3.0.1 of the project
+repository, \href{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1}{github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1}.
+The release archive is the file \texttt{reproduction-code-and-data-v3.0.1.zip}. The revision's
 reproduction package, including the verification records described in
 \S\ref{sec:audit-summary}, is included with the submission. The numerical values are theoretical
 outputs, not experimental measurements.
@@ -111,9 +115,11 @@
 The author set the research direction, chose the models and claims, and is responsible for the
 final text. OpenAI Codex (2026; exact build not recorded) assisted with literature searches,
 mathematical checking, numerical scripts, and drafting of the original v1.1.0 manuscript. The
-v2.0.0/v3.0.0 revision used a DeepSeek Harness coding agent (DeepSeek Flash model, 2026) for
-independent re-derivation, proof auditing, literature verification, numerical reproduction, and
-LaTeX editing. The author specified the checks, reviewed the audit records, and is responsible for
-verifying and approving the final text. The figures were plotted with Matplotlib from numerical
-calculations based on the theoretical models. No experimental data or AI image-generation tools
-were used. The author takes responsibility for the manuscript and its conclusions.
+v2.0.0/v3.0.0 revision and the final mathematical repair reported here used a DeepSeek Harness
+coding agent (DeepSeek Flash model; exact build not recorded; 7 December 2026) for independent
+re-derivation, proof auditing, literature verification, numerical reproduction, and LaTeX editing;
+OpenAI Codex was not used for the final repair. The author specified the checks, reviewed the audit
+records, and is responsible for verifying and approving the final text. The figures were plotted
+with Matplotlib from numerical calculations based on the theoretical models. No experimental data
+or AI image-generation tools were used. The author takes responsibility for the manuscript and its
+conclusions.
```

### `manuscript.tex`

```diff
--- v3.0.0/manuscript.tex
+++ v3.0.1/manuscript.tex
@@ -18,7 +18,8 @@
 \newcommand{\dd}{\mathrm d}
 \graphicspath{{figures/}}
 \title{Energy-constrained certification of\\ monitored quantum dynamics}
-\author{Yue Wang\\[2pt]\small Sichuan University}
+\author{Yue Wang\\[2pt]\small Sichuan University\\[1pt]\small ORCID:
+\href{https://orcid.org/0009-0003-9619-2827}{0009-0003-9619-2827}}
 \date{}
 \hypersetup{pdftitle={Energy-constrained certification of monitored quantum dynamics},
             pdfauthor={Yue Wang}}
@@ -129,9 +130,10 @@
 floor (Theorem~\ref{thm:robust}). For the associated one-count erasure experiment we give the
 history-wise risk (Theorem~\ref{thm:strong}), an exact finite-horizon linear program for the
 averaged budget (Theorem~\ref{thm:average}), and the averaged-budget exponent
-(Theorem~\ref{thm:exponent}). The two parts share the resource logic---energy buys the probability
-of a useful record, and adaptive control decides where to spend it---but they are mathematically
-independent; no unified theorem is claimed.
+(Theorem~\ref{thm:exponent}). The two parts share the resource logic
+\emph{Energy \(\to\) Opportunity \(\to\) Evidence}---energy buys the probability of a useful
+record, and adaptive control decides where to spend it---but they are mathematically independent;
+no unified theorem is claimed.
 
 \paragraph{Scope and significance.}
 The results give a quantitative way to decide whether a certification budget is better spent on
```

### `references.bib`

```diff
--- v3.0.0/references.bib
+++ v3.0.1/references.bib
@@ -293,7 +293,7 @@
   author = {Wang, Yue},
   title  = {Supplemental Material for ``Energy-constrained certification of monitored quantum dynamics''},
   year   = {2026},
-  note   = {See Supplemental Material at [URL will be inserted by publisher] for the finite-sample linear program, the positive-background benchmarks, and the numerical specification. Numerical code and data are available at \url{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.0}}
+  note   = {See Supplemental Material at [URL will be inserted by publisher] for the finite-sample linear program, the positive-background benchmarks, and the numerical specification. Numerical code and data are available at \url{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1}}
 }
 
 @article{shirokov,
```

### `supplement.tex`

```diff
--- v3.0.0/supplement.tex
+++ v3.0.1/supplement.tex
@@ -9,7 +9,8 @@
 \newcommand{\Pp}{\mathbb P}
 \title{Supplemental Material: Fixed positive background,\\ finite-use optimization, and reproduction\\
 \large Accompanying \emph{Energy-constrained certification of monitored quantum dynamics}}
-\author{Yue Wang\\[2pt]\small Sichuan University}
+\author{Yue Wang\\[2pt]\small Sichuan University\\[1pt]\small ORCID:
+\href{https://orcid.org/0009-0003-9619-2827}{0009-0003-9619-2827}}
 \date{}
 \hypersetup{pdftitle={Supplemental Material: Fixed positive background, finite-use optimization, and reproduction}}
 \begin{document}
@@ -178,8 +179,8 @@
 \texttt{instrument-rates.csv} and \texttt{positive\_background\_results.csv}; and
 \texttt{RUN-INSTRUCTIONS.md}. The scripts require Python 3 with NumPy, SciPy, and Matplotlib. They
 are deterministic; no random seeds are needed. The figures in the main article are regenerated by
-these scripts. The archive of the v3.0.0 release is available at
-\href{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.0}{the v3.0.0
+these scripts. The archive of the v3.0.1 release is available at
+\href{https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1}{the v3.0.1
 release page}. The numerical values are theoretical outputs, not experimental data.
 \end{sloppypar}
 
@@ -226,10 +227,14 @@
 \item \emph{Theorem 4.2.} The block inverse is now verified explicitly: the domains and ranges of
 \(T,G,D\) are identified, \(T\) is inverted by a finite nilpotent series, \(D\) by a Neumann series,
 and both \(B_\psi R=I\) and \(RB_\psi=I\) are checked. The constants depend only on \(q,c\).
-\item \emph{Appendix H.} The fixed-sequence converse is proved with a Berry--Esseen/variance
-dichotomy; the upper concave envelope and the two-energy time sharing are stated as lemmas; the
-random cyclic shift enforces the per-round budget. The strict advantage over preselected schedules
-follows from the envelope bound.
+\item \emph{Appendix H.} The fixed-sequence converse uses the split \(V<M^{3/4}\) and
+\(V\ge M^{3/4}\). In the low-variance case, the Hellinger affinity gives
+\(H_M\ge e^{-\sum f}\) and hence
+\(R_M\ge\frac12e^{-2\sum f}=e^{-\sum f-o(M)}\); the earlier \(V<M^{4/3}\) inference
+\(\sum f=o(M)\) was invalid and is replaced. In the high-variance case, Berry--Esseen gives
+\(CM^{-1/8}\) and a window of width \(\sqrt{V}\log M=o(M)\). The upper concave envelope and the
+two-energy time sharing are stated as lemmas; the random cyclic shift enforces the per-round
+budget. The strict advantage over preselected schedules follows from the envelope bound.
 \end{itemize}
 
 \subsection*{Counterexample search}
```
