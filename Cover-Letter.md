# Cover Letter

**To:** The Editors, *PRX Quantum*

**Re:** *Energy-constrained certification of monitored quantum dynamics*
**Author:** Yue Wang, Sichuan University
**ORCID:** [0009-0003-9619-2827](https://orcid.org/0009-0003-9619-2827)
**Version:** v3.0.2 (final submission revision of v3.0.1)

Dear Editors,

Please consider the manuscript *Energy-constrained certification of monitored quantum dynamics*
for publication in *PRX Quantum*. The paper asks how a monitored quantum device should spend a
fixed mean probe energy to certify that it still works, and what error exponent adaptive feedback
can achieve when the mean-energy budget must hold at every call, separately under every
hypothesis.

**Key results.**

1. **An exact instrument-level reduction.** For memoryless monitored instruments on a
   finite-dimensional input support, with trace-matched branches and exact branch readout by
   energy-optimal frontier probes, the optimal Bayes risk of arbitrary adaptive quantum strategies
   equals that of a controlled classical experiment at every finite horizon. An action of budget
   \(e\) produces an informative record with probability \(g(e)\), the opportunity curve, and
   otherwise an erasure (Theorem 2.1).
2. **An exact scalar exponent and a zero-budget discontinuity.** For two common-support fault laws
   the optimal Bayes error exponent is the minimum of two directional exponents. It jumps at zero
   budget exactly when \(0<g(0)<g(B)\), and the horizon needed for a target rate grows only
   logarithmically in \(B/E\) (Theorem 2.2). For finitely many laws one policy meets every
   hypothesis-specific budget (Theorem 2.3).
3. **A computable finite-horizon policy.** For the one-count erasure model, a finite linear program
   gives the exact optimal finite-horizon strategy; it is not a relaxation (Theorems 5.1–5.3).
4. **A separate bosonic frontier.** For a fixed-gain bosonic amplifier the conditional dark-record
   energy is exact, the joint energy obeys a two-sided bound, and the orders are stable under a
   positive vacuum-fidelity floor (Theorems 4.1–4.2).

The reduction is an instrument-level extension of the exact reduction of Huang, Lami, and Wilde
[*PRX Quantum* **5**, 020354 (2024), Eqs. (8)–(10)]; the simultaneous-budget principle is that of
Hsu and Wang [*IEEE Trans. Inf. Theory* **71**, 6546 (2025), Thm. 2]. The new elements are the
trace-matched instrument class with an energy-dependent opportunity curve, the zero-budget jump
criterion, the logarithmic crossover, the conditional vacuum frontier and its robustness, and the
exact finite LP. The paper states these relations explicitly, uses no “first” or “breakthrough”
claim, and separates exact statements from order statements and numerical benchmarks.

**What changed in this version.** The full review flagged Eq. (12) in Section 2.4 and the
conditional-amplitude bound in Theorem 4.2. In the current 43-page baseline, the quoted erroneous
forms are **not present**: the baseline already has

\[
F=\eta\bigl[r\ket0\bra0+(1-r)\ket1\bra1\bigr],
\qquad
g(e)=\eta[r+(1-2r)e],
\]

and the conditional amplitude

\[
\frac{H}{s\sqrt L},
\qquad
L=\left\lceil\left(\frac{H}{s\epsilon}\right)^2\right\rceil.
\]

The final version adds explicit derivations of both facts, checks the \(r=0,1/2\) boundaries, the
\(m+1\) truncation, the conditional and joint energy orders, and regenerates Figure 1. The
Appendix H \(V=M^{3/4}\) / Berry–Esseen repair from v3.0.1 is preserved. **No formula, theorem
statement, constant, or numerical value was changed.** The audit trail is in
`Equation-12-Repair.md`, `Theorem-42-Repair.md`, and `Final-Mathematical-Audit.md`.

The paper is in scope for *PRX Quantum*: quantum metrology and sensing, open quantum systems,
quantum tomography/verification, and quantum control. It is a rigorous specialist contribution,
not a general theory of monitored dynamics or arbitrary channel discrimination. The two parts share
the resource logic Energy → Opportunity → Evidence, but they are mathematically independent and no
unified theorem is claimed.

This manuscript is not under consideration elsewhere. It is a revision of the author's earlier
v1.1.0/v2.0.0/v3.0.0/v3.0.1 versions. The author received no funding for this work and declares no
competing interests. No experimental data were used; the numerical code and data are available at
[GitHub release v3.0.2](https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.2).
The AI-use disclosure is included in the manuscript and in `AI-Disclosure.md`.

**Suggested referees** (experts in the closest areas; no excluded referees): Z. Huang, L. Lami,
M. M. Wilde (quantum channel discrimination and energy-constrained sensing); C.-Y. Hsu and
I.-H. Wang (active sequential hypothesis testing); R. Nair (bosonic channel discrimination);
W. Górecki and R. Di Candia (bosonic noisy metrology). The author has no conflict with these
researchers.

Thank you for your consideration.

Sincerely,
Yue Wang
Sichuan University
ORCID: [0009-0003-9619-2827](https://orcid.org/0009-0003-9619-2827)
