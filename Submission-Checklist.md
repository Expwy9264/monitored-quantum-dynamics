# Submission Checklist — PRX Quantum (v3.0.1)

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Author:** Yue Wang, Sichuan University
**ORCID:** [0009-0003-9619-2827](https://orcid.org/0009-0003-9619-2827)
**Version:** v3.0.1 (final mathematical repair of v3.0.0)
**Date:** 7 December 2026

---

## 1. Official PRX Quantum requirements (verified)

| Requirement | Source | Status |
|---|---|---|
| Scope: quantum information science and technology, including quantum metrology and sensing, open quantum systems, quantum tomography/verification, quantum control | [PRX Quantum Scope](https://journals.aps.org/prxquantum/scope) | In scope |
| Highly selective; exceptional advance, connection, capabilities, or insight | [About PRX Quantum](https://journals.aps.org/prxquantum/about) | Plausible; assessed honestly in §7 |
| Research Articles have no length limit | [Information for Authors](https://journals.aps.org/prxquantum/authors) | 43 pp with appendices; no limit issue |
| PDF sufficient for peer review; REVTeX source preferred for production | [Information for Authors](https://journals.aps.org/prxquantum/authors) | PDF submission-ready; source is standard LaTeX; optional REVTeX conversion at acceptance |
| Main paper stands alone; Supplemental Material for details, not to avoid a length limit | [Supplemental Material Instructions](https://journals.aps.org/authors/supplemental-material-instructions) | Main paper has theorem statements, logic, appendices; SM has finite LP, numerical specification, verification records |
| SM cited as one numbered reference; APS format | [Supplemental Material Instructions](https://journals.aps.org/authors/supplemental-material-instructions) | `references.bib` uses the APS wording plus the public v3.0.1 URL |
| Data Availability Statement | [APS Editorial Policies](https://journals.aps.org/authors/editorial-policies) | In the manuscript and `Data-Availability.md` |
| AI Use Disclosure, with tool/version, how assisted, how directed/verified | [APS AI policy](https://journals.aps.org/authors/appropriate-use-ai-tools) | In the manuscript under “AI Use Disclosure” below the COI statement; full version in `AI-Disclosure.md` |
| Cover letter with context, findings, submission history, recommended/excluded referees | [Information for Authors](https://journals.aps.org/prxquantum/authors) | `Cover-Letter.md` |
| Single-anonymized peer review | [Information for Authors](https://journals.aps.org/prxquantum/authors) | Author identity public; no action |
| ORCID for corresponding author | [Information for Authors](https://journals.aps.org/prxquantum/authors) | **0009-0003-9619-2827** |
| Popular Summary before publication | [Information for Authors](https://journals.aps.org/prxquantum/authors) | `Popular-Summary.md` |
| Open access / APC | [Information for Authors](https://journals.aps.org/prxquantum/authors) | Author to confirm the APC route at submission |

---

## 2. Files

| File | Present | Notes |
|---|---|---|
| `PRXQuantum-Manuscript.pdf` | [x] | 43 pp, compiled from `manuscript.tex` |
| `manuscript.tex` | [x] | self-contained source; compiles in a clean directory |
| `references.bib` | [x] | 33 entries; 33/33 cited |
| `Supplemental-Material.pdf` | [x] | 5 pp; finite LP, numerical specification, verification records |
| `Final-Mathematical-Audit.md` | [x] | P0-1–P0-4 and core theorem audit |
| `Lemma-H1-Repair.md` | [x] | the H.1 error and the full repair |
| `Theorem-H1-Verification.md` | [x] | converse, attainment, strict advantage, four benchmarks |
| `Theorem-42-Verification.md` | [x] | block inverse, two-sided identity, energy orders |
| `Final-Theorem-Verification-Matrix.md` | [x] | statuses |
| `Final-Revision-Report.md` | [x] | final report |
| `Changes-Diff.md` | [x] | v3.0.0 → v3.0.1 semantic table + diff |
| `P0-P3-Completion-Matrix.md` | [x] | all task items + acceptance criteria |
| `Cover-Letter.md` | [x] | ORCID; v3.0.1 repair note; referees |
| `AI-Disclosure.md` | [x] | Codex vs DeepSeek distinction |
| `Data-Availability.md` | [x] | v3.0.1 release; no experimental data |
| `Novelty-Comparison.md` | [x] | closest prior art + recent PRX Quantum |
| `Popular-Summary.md` | [x] | nontechnical summary |
| `reproduction-code/` | [x] | six scripts, run instructions, supplement |
| `numerical-data/` | [x] | CSVs, four figures, Figure 4 LP points, supplement |

---

## 3. Mathematical status

| Result | Status | Basis |
|---|---|---|
| Lemma H.1 | **VERIFIED** | v3.0.1 repair: \(V<M^{3/4}\) Hellinger; \(V\ge M^{3/4}\) Berry–Esseen \(M^{-1/8}\) |
| Theorem H.1 | **VERIFIED** | converse + attainment + strict advantage; four benchmarks |
| Theorem 4.2 | **VERIFIED** | Lemma 4.1; \(B_\psi R=RB_\psi=I\); energy orders |
| Theorem 2.1 | **VERIFIED** | Appendix A |
| Theorem 2.2 | **VERIFIED** | Appendix B |
| Theorem 2.3 | **VERIFIED** | Appendix C |
| Theorem 4.1 | **VERIFIED** | §4.1 |
| Theorem 5.1 | **VERIFIED** | §5.1 |
| Theorem 5.2 | **VERIFIED** | Appendix D |
| Theorem 5.3 | **VERIFIED** | Appendix E |
| Numerical claims | **VERIFIED** | six scripts; CSV hashes; 60-digit; LP |
| Physical-device claims | **PLAUSIBLE** | model-level; no device data |
| Novelty | **PARTIALLY PRIOR** | see `Novelty-Comparison.md` |

**Errors corrected in v3.0.1:**

1. Lemma H.1 low-variance inference \(V<M^{4/3}\Rightarrow\sum f=o(M)\) — false; repaired.
2. Independent-probe benchmark direction “no larger” — should be “no smaller”; corrected.
3. Theorem H.1 attainment rounding — explicit point-mass/replacement; corrected.

No theorem statement was weakened. No new assumption was added. No counterexample to a stated
theorem was found.

---

## 4. Compilation and consistency

- [x] `PRXQuantum-Manuscript.pdf` compiles from `manuscript.tex` with Tectonic 0.16.9.
- [x] `Supplemental-Material.pdf` compiles from `supplement.tex` (5 pp).
- [x] No undefined references or citations; no BibTeX errors.
- [x] Theorem numbers: 2.1–2.3, 4.1–4.2, 5.1–5.3, H.1; Lemma H.1.
- [x] The PDF is compiled from the v3.0.1 source, not from the v3.0.0 PDF.
- [x] `manuscript.tex` is self-contained; `references.bib` and `figures/` are the only dependencies.

---

## 5. Numerical reproduction

- [x] Six scripts exit 0 in ~25 s.
- [x] CSVs byte-identical: `E772CAB6…`, `F0F76076…`.
- [x] Figures 1–4 regenerate.
- [x] 60-digit recomputation of the headline numbers; independent LP.
- [x] Figure 4 three LP optima: 5 calls `0.4083796698890241`; 10 calls `0.3465811146847281`;
  20 calls `0.2774406243974477`.
- [x] Reproduction archive: `reproduction-code-and-data-v3.0.1.zip`, SHA-256
  `105C7286AA28FD92CFA0F7AE07A79B6FE3F2F5D7FE955294F4E2D81A87597CB8`.

---

## 6. References, data, and GitHub

- [x] 33 references; 33/33 cited; DOIs/arXiv verified.
- [x] All cited keys have entries; no uncited entries.
- [x] Data Availability Statement present; no experimental data.
- [x] ORCID included in the manuscript, supplement, cover letter, and DAS.
- [x] GitHub release v3.0.1: tag `v3.0.1` (commit `9770562`), asset `reproduction-code-and-data-v3.0.1.zip`.
- [x] v3.0.0 retained as a historical release; v3.0.1 is the corrected version.

---

## 7. PRX Quantum fit and desk-rejection risks

**Fit.** The paper is in scope: quantum metrology/sensing, open quantum systems, quantum
tomography/verification, quantum control. It offers an exact instrument-level reduction, a sharp
zero-budget resource law, a computable finite LP, and a separate bosonic frontier.

**Honest assessment.** This is a strong specialist contribution, not a general theory of monitored
dynamics or arbitrary channel discrimination. The reduction technique is an extension of
Huang–Lami–Wilde 2024; the simultaneous-budget principle is Hsu–Wang 2025; the two parts are
mathematically independent. PRX Quantum's standard is “exceptional advance/connection/
capabilities/insight”; the fit is plausible but not assured.

**Main desk-rejection risks:**

1. **Incremental novelty** relative to Huang–Lami–Wilde 2024 and Hsu–Wang 2025.
2. **Restrictive assumptions**: trace matching, frontier readability, memoryless fresh
   environments, finite-dimensional support.
3. **Two independent parts**: no unified theorem.
4. **No experiment/device data**.
5. **Length and technical density**: 43 pp.
6. **The zero-budget jump** may be viewed as a model artifact of the opportunity curve.

**Mitigation in the manuscript.** The prior-art relation is stated explicitly; no
“first/breakthrough/universal” language; exact statements separated from order statements and
numerical benchmarks; the assumption counterexamples are included; the cover letter is bounded.

---

## 8. Pre-submission actions

1. Author to approve the final text and the PRX Quantum-oriented framing.
2. Author to confirm the APC/open-access route in the submission system.
3. Author to fill referee e-mail addresses if the system requires them.
4. Optional: convert the source to the APS REVTeX template for production; the PDF is already
   submission-ready for peer review.
5. Author to confirm the title “monitored quantum dynamics” with the Introduction's definition, or
   change it to “monitored quantum instruments” if preferred.

---

## 9. Final verdict

**READY FOR PRX QUANTUM SUBMISSION (v3.0.1).**

All ten acceptance criteria are met: Lemma H.1 is repaired; Theorem H.1 is verified; the adaptive
strict-advantage claims are supported against the strongest benchmark; Theorem 4.2 is verified;
the other core theorems have no unresolved fatal gap; all figures/numerics reproduce; the
literature and submission norms are correct; the AI disclosure is accurate; LaTeX compiles; the
PDF, source, and supplement are consistent.

Residual risks in §7 are editorial/scope risks, not unresolved mathematical defects.

**If the author or editors require a broader unified claim, the verdict would become NOT READY:**
the paper does not unify the instrument and amplifier parts, does not characterize the full
exponent region, and does not remove the trace-matching/frontier-readability assumptions. No such
claim was added.
