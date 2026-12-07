# Novelty and Prior-Art Comparison — PRX Quantum Revision (v3.0.2)

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Date:** 7 December 2026
**Scope:** compare the revised paper with the closest prior art and with recent PRX Quantum
papers, state what is genuinely new, and assess the PRX Quantum fit honestly.

**What changed in v3.0.1.** The v3.0.0 Lemma H.1 low-variance inference was invalid; v3.0.1
repairs the proof (split \(M^{3/4}\), Hellinger low-variance, Berry–Esseen \(M^{-1/8}\)
high-variance). The theorem statements and the novelty assessment are unchanged. The repair
strengthens the technical case but does not change the prior-art relation.

**What changed in v3.0.2.** The review-flagged Eq. (12) and Theorem 4.2 forms are not present in
the v3.0.1 baseline; the baseline already has the correct forms. v3.0.2 adds explicit derivations
and boundary checks. No formula, theorem, or numerical result changed; the novelty assessment is
unchanged.

---

## 1. The closest prior art

| Work | Model and assumptions | Main conclusion | Relation to this paper |
|---|---|---|---|
| **Nitinawarat, Atia, Veeravalli**, *IEEE Trans. Autom. Control* **58**, 2451 (2013), DOI [10.1109/TAC.2013.2261188](https://doi.org/10.1109/TAC.2013.2261188) | Controlled sensing for multihypothesis testing; each action has a fixed cost; adaptive policies; fixed-length or sequential. | Chernoff-type error exponents; a stationary probe is optimal for the binary fixed-length problem; the multihypothesis exponent region is characterized. | The action cost is fixed, not an energy-dependent opportunity probability; there is no trace-matched instrument, no roundwise per-hypothesis energy budget, and no zero-budget jump. |
| **Hayashi**, *IEEE Trans. Inf. Theory* **55**, 3807 (2009), DOI [10.1109/TIT.2009.2023726](https://doi.org/10.1109/TIT.2009.2023726) | Adaptive vs nonadaptive quantum channel discrimination; classical channels. | Adaptive strategies do not improve the asymptotic exponent in the covered classes. | Explains why the strict improvement here must be budget-induced, not a generic adaptive advantage. |
| **Salek, Hayashi, Winter**, *Phys. Rev. A* **105**, 022419 (2022), DOI [10.1103/PhysRevA.105.022419](https://doi.org/10.1103/PhysRevA.105.022419) | Adaptive vs nonadaptive asymptotic channel discrimination for general channels. | No asymptotic advantage of adaptivity in the relevant settings; the comparison depends on the channel class. | Same role as Hayashi; the present paper cites it to delimit the adaptive-advantage claim. |
| **Wilde, Berta, Hirche, Kaur**, *Lett. Math. Phys.* **110**, 2277 (2020), DOI [10.1007/s11005-020-01297-7](https://doi.org/10.1007/s11005-020-01297-7) | Amortized channel divergence; energy-constrained channel discrimination; Stein bound. | Energy-constrained Stein bound (Prop. 16, Eq. (124)) and a general framework for energy-constrained discrimination. | Provides the framework; does not give the instrument-level reduction, the opportunity curve, or the roundwise Bayes exponent. |
| **Huang, Lami, Wilde**, *PRX Quantum* **5**, 020354 (2024), DOI [10.1103/PRXQuantum.5.020354](https://doi.org/10.1103/PRXQuantum.5.020354) | Bosonic dephasing channels; most general adaptive strategies; no explicit energy budget in the reduction. | Exact reduction of adaptive discrimination/estimation to classical problems (Eqs. (8)--(10)); exact exponents for dephasing channels. | The reduction technique is prior art. The present paper extends it to trace-matched instruments with an energy-dependent \(g(e)\) and roundwise per-hypothesis budgets. This is the closest conceptual precedent. |
| **Huang, Lami, Singh, Wilde**, *Phys. Rev. A* **114**, 032441 (2026), DOI [10.1103/fypm-kjt6](https://doi.org/10.1103/fypm-kjt6) | Energy-constrained bosonic channel discrimination; fully adaptive protocols. | Energy-constrained chain rule and an upper bound on exponents of fully adaptive protocols (Prop. 1). | Upper bounds, not an exact instrument-level reduction/exponent; no monitored instrument, no zero-budget jump. |
| **Hsu, Wang**, *IEEE Trans. Inf. Theory* **71**, 6546 (2025), DOI [10.1109/TIT.2025.3588527](https://doi.org/10.1109/TIT.2025.3588527) | Classical active sequential multihypothesis testing; a family of expected budget constraints imposed separately under each hypothesis. | One test attains the optimal error-exponent region (Thm. 2). | The simultaneous-budget principle is prior art. The present Theorem 2.3 is the fixed-horizon, roundwise-budget, instrument-level analogue and gives only the scalar minimum pairwise exponent. |

**What is not claimed as new:** the classical-to-quantum reduction idea itself (Huang--Lami--Wilde
2024), the simultaneous-budget principle (Hsu--Wang 2025), the Chernoff/error-exponent method, and
the energy-constrained channel-discrimination framework (Wilde et al. 2020). The paper cites all of
these and states the relation explicitly.

**What is new in this paper:**

1. The **trace-matched instrument class** with an energy-dependent opportunity curve \(g(e)\), a
   frontier-readable branch, and hypothesis-specific roundwise budgets; the exact finite-horizon
   reduction of Theorem 2.1 for this class.
2. The **scalar Bayes exponent** \(\min\{\Gamma_0,\Gamma_1\}\), the **zero-budget jump criterion**
   \(0<g(0)<g(B)\), the **logarithmic crossover**, and the low-energy \(\kappa E\) law
   (Theorem 2.2).
3. The **fixed-horizon, roundwise, instrument-level multi-hypothesis policy** with one common
   offset and a third-candidate bound (Theorem 2.3), stated as the analogue of Hsu--Wang Thm. 2.
4. The **conditional vacuum frontier** (exact), the **joint two-sided frontier**, the
   **vacuum-fidelity robustness**, and the **exact finite LP** for the one-count erasure model
   (Theorems 4.1--4.2, 5.1--5.3). These are independent of the instrument reduction.

---

## 2. Recent PRX Quantum papers

The following papers were selected because they are close in subject (quantum sensing, adaptive
measurement, channel discrimination, bosonic information, quantum instruments) and because they
illustrate the PRX Quantum editorial standard. Metadata was verified via Crossref/OpenAlex; the
contribution comparison is based on the abstract and, where stated, the full text.

| Paper | What it does | What it does not do | Relation to this paper |
|---|---|---|---|
| **Huang, Lami, Wilde**, *PRX Quantum* **5**, 020354 (2024), DOI [10.1103/PRXQuantum.5.020354](https://doi.org/10.1103/PRXQuantum.5.020354) | Exact sensing/discrimination limits for bosonic dephasing channels; exact reduction of adaptive strategies to classical tests. | No monitored instrument, no energy-dependent opportunity curve, no roundwise per-hypothesis budget, no zero-budget jump. | The reduction technique is the closest precedent; the present paper's new elements are the instrument class and the resource law. |
| **Górecki, Albarelli, Felicetti, Di Candia, Maccone**, *PRX Quantum* **6**, 020351 (2025), DOI [10.1103/PRXQuantum.6.020351](https://doi.org/10.1103/PRXQuantum.6.020351) | Time--energy tradeoff in bosonic noisy quantum metrology; precision bounds for adaptive schemes under energy constraints. | No hypothesis-testing error exponent, no dark-record energy, no instrument reduction. | Same resource theme (energy vs time), different task (estimation vs certification). The present amplifier part is complementary, not overlapping. |
| **Faist, Woods, Albert, Renes, Eisert, Preskill**, *PRX Quantum* **4**, 040336 (2023), DOI [10.1103/PRXQuantum.4.040336](https://doi.org/10.1103/PRXQuantum.4.040336) | Time--energy uncertainty relation for noisy quantum metrology; accuracy conditions. | No channel discrimination exponent, no monitored instrument. | Conceptual background for energy-constrained bosonic protocols; not a prior derivation of the present results. |
| **Burenkov, Jabir, Battou, Polyakov**, *PRX Quantum* **1**, 010308 (2020), DOI [10.1103/PRXQuantum.1.010308](https://doi.org/10.1103/PRXQuantum.1.010308) | Time-resolving quantum measurement for energy-efficient large-alphabet communication; experiment. | No instrument certification, no adaptive Bayes exponent, no dark-record frontier. | Demonstrates the practical relevance of measurement time/energy tradeoffs; the present paper is theory. |
| **Ji, Chitambar**, *PRX Quantum* **5**, 010340 (2024), DOI [10.1103/PRXQuantum.5.010340](https://doi.org/10.1103/PRXQuantum.5.010340) | Resource theory of programmable quantum instruments; incompatibility and quantum memory. | No energy budget, no hypothesis-testing exponent, no bosonic amplifier. | Closest PRX Quantum paper on instruments; the present paper uses a different instrument class and a discrimination/certification objective. |
| **Izumi, Neergaard-Nielsen, Andersen**, *PRX Quantum* **2**, 020305 (2021), DOI [10.1103/PRXQuantum.2.020305](https://doi.org/10.1103/PRXQuantum.2.020305) | Adaptive generalized measurement for unambiguous discrimination of QPSK coherent states; experiment. | No channel/instrument certification, no energy-constrained exponent. | Adaptive measurement in a different setting; not a prior derivation. |

The PRX Quantum papers above are published in the journal's core areas (quantum metrology and
sensing, channel discrimination, quantum instruments, quantum measurement). The present paper is in
the same scope. The question is whether its contribution meets the journal's **exceptional**
standard, not whether it is in scope.

---

## 3. What the paper genuinely adds

1. **A reusable instrument-level reduction.** Theorem 2.1 applies to any memoryless instrument
   satisfying trace matching and frontier readability, with an arbitrary concave opportunity curve.
   It is exact at every finite horizon and preserves hypothesis-specific roundwise budgets. This is
   more general than a single-channel calculation and gives a template for monitored reset,
   correction, and feedback faults.
2. **A sharp resource law.** The zero-budget jump \(0<g(0)<g(B)\) is a qualitative change in the
   error exponent at an arbitrarily small positive budget, with a logarithmic crossover. It is not
   visible in fixed-cost controlled sensing, and it is testable from measured herald probabilities.
3. **A computable finite-horizon policy.** The finite LP of Theorem 5.2 is exact, not a relaxation;
   it gives the optimal finite-horizon strategy for the one-count erasure model. This is the most
   directly usable result for a device-oriented reader.
4. **A separate bosonic frontier.** The conditional dark-record energy is exact and grows as
   \(\epsilon^{-2}\); the joint energy is a two-sided bound of fixed additive width and grows as
   \(\sqrt{\log(1/\epsilon)}\). The robustness theorem shows the orders survive a positive vacuum
   fidelity. This is independent bosonic quantum-information content.

---

## 4. PRX Quantum fit and rejection risks

**Scope.** The paper fits PRX Quantum's scope: quantum metrology and sensing, quantum information
theory, open quantum systems, and quantum tomography/verification are explicit subject areas. It
also speaks to quantum control and quantum architectures.

**Editorial standard.** PRX Quantum describes itself as highly selective, publishing research that
is a "milestone achievement" or "an important leap in understanding," with "exceptional advance,"
"exceptional connection," "exceptional capabilities," or "exceptional insight." The present paper
is a rigorous specialist contribution. Its strongest claims are:

- an exact reduction for a new instrument class (not a new reduction technique);
- a sharp zero-budget jump (a new resource law, but for a specific model);
- an exact finite LP (a computable method);
- a new bosonic frontier (independent content).

It is **not** a general theory of monitored dynamics or of arbitrary channel discrimination, and it
does not claim to be. The two parts are independent, connected only by the resource logic.

**Main rejection risks.**

1. **Incremental novelty relative to Huang--Lami--Wilde 2024 and Hsu--Wang 2025.** The reduction
   technique and the simultaneous-budget principle are prior art. A referee may see the paper as an
   application/extension rather than a new conceptual advance.
2. **Restrictive assumptions.** Trace matching, frontier readability, memoryless fresh
   environments, and finite-dimensional support are strong. The paper gives counterexamples when
   they fail, but a device-oriented referee may ask how often they hold.
3. **Two independent parts.** The instrument certification and the bosonic amplifier are not
   unified. The paper says so honestly, but a broad-audience journal may prefer a single coherent
   story.
4. **No experiment.** The physical implementation is a model-level operation list; there are no
   device data. PRX Quantum publishes theory, but the impact case is weaker without an experimental
   anchor.
5. **Length and complexity.** The manuscript is 42 pages with appendices. The main message is
   clear, but the technical density is high.
6. **The zero-budget jump may be viewed as a model artifact.** It follows from the opportunity
   curve and the common-support assumption; a referee may ask whether it survives a more realistic
   instrument model.

**Honest assessment.** The paper is a strong specialist contribution with a genuine new resource
law and a computable method. The PRX Quantum fit is plausible but not assured. The cover letter and
abstract should emphasize the exact reduction, the zero-budget jump, the finite LP, and the bosonic
frontier, and should not use "breakthrough," "universal," or "first." If the editors judge the
advance insufficiently broad, the natural alternative is Physical Review A; the paper's technical
content is PRA-ready.

---

## 5. References (verified)

1. S. Nitinawarat, G. K. Atia, V. V. Veeravalli, *IEEE Trans. Autom. Control* **58**, 2451 (2013), DOI 10.1109/TAC.2013.2261188.
2. M. Hayashi, *IEEE Trans. Inf. Theory* **55**, 3807 (2009), DOI 10.1109/TIT.2009.2023726.
3. F. Salek, M. Hayashi, A. Winter, *Phys. Rev. A* **105**, 022419 (2022), DOI 10.1103/PhysRevA.105.022419.
4. M. M. Wilde, M. Berta, C. Hirche, E. Kaur, *Lett. Math. Phys.* **110**, 2277 (2020), DOI 10.1007/s11005-020-01297-7.
5. Z. Huang, L. Lami, M. M. Wilde, *PRX Quantum* **5**, 020354 (2024), DOI 10.1103/PRXQuantum.5.020354.
6. Z. Huang, L. Lami, V. Singh, M. M. Wilde, *Phys. Rev. A* **114**, 032441 (2026), DOI 10.1103/fypm-kjt6.
7. C.-Y. Hsu, I.-H. Wang, *IEEE Trans. Inf. Theory* **71**, 6546 (2025), DOI 10.1109/TIT.2025.3588527.
8. W. Górecki, F. Albarelli, S. Felicetti, R. Di Candia, L. Maccone, *PRX Quantum* **6**, 020351 (2025), DOI 10.1103/PRXQuantum.6.020351.
9. P. Faist, M. P. Woods, V. V. Albert, J. M. Renes, J. Eisert, J. P. Preskill, *PRX Quantum* **4**, 040336 (2023), DOI 10.1103/PRXQuantum.4.040336.
10. I. A. Burenkov, M. V. Jabir, A. Battou, S. V. Polyakov, *PRX Quantum* **1**, 010308 (2020), DOI 10.1103/PRXQuantum.1.010308.
11. K. Ji, E. Chitambar, *PRX Quantum* **5**, 010340 (2024), DOI 10.1103/PRXQuantum.5.010340.
12. S. Izumi, J. S. Neergaard-Nielsen, U. L. Andersen, *PRX Quantum* **2**, 020305 (2021), DOI 10.1103/PRXQuantum.2.020305.

**Official PRX Quantum pages consulted:**
- [About / scope and editorial criteria](https://journals.aps.org/prxquantum/about)
- [Scope](https://journals.aps.org/prxquantum/scope)
- [Information for authors](https://journals.aps.org/prxquantum/authors)
- [APS AI use policy](https://journals.aps.org/authors/appropriate-use-ai-tools)
- [APS Supplemental Material instructions](https://journals.aps.org/authors/supplemental-material-instructions)
- [APS editorial policies / data availability](https://journals.aps.org/authors/editorial-policies)
