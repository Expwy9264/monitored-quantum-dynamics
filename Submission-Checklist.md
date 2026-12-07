# Submission Checklist — PRX Quantum (v3.0.2)

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Author:** Yue Wang, Sichuan University
**ORCID:** [0009-0003-9619-2827](https://orcid.org/0009-0003-9619-2827)
**Version:** v3.0.2 (final submission revision of v3.0.1)
**Date:** 7 December 2026

---

## 1. Official PRX Quantum requirements (verified)

| Requirement | Source | Status |
|---|---|---|
| Scope: quantum information science and technology, including quantum metrology and sensing, open quantum systems, quantum tomography/verification, quantum control | [PRX Quantum Scope](https://journals.aps.org/prxquantum/scope) | In scope |
| Highly selective; exceptional advance, connection, capabilities, or insight | [About PRX Quantum](https://journals.aps.org/prxquantum/about) | Plausible; assessed honestly in §7 |
| Research Articles have no length limit | [Information for Authors](https://journals.aps.org/prxquantum/authors) | 44 pp; no limit issue |
| PDF sufficient for peer review; REVTeX source preferred for production | [Information for Authors](https://journals.aps.org/prxquantum/authors) | PDF submission-ready; source is standard LaTeX; optional REVTeX conversion at acceptance |
| Main paper stands alone; Supplemental Material for details, not to avoid a length limit | [Supplemental Material Instructions](https://journals.aps.org/authors/supplemental-material-instructions) | Main paper has theorem statements, logic, appendices; SM has finite LP, numerical specification, verification records |
| SM cited as one numbered reference; APS format | [Supplemental Material Instructions](https://journals.aps.org/authors/supplemental-material-instructions) | `references.bib` uses the APS wording plus the public v3.0.2 URL |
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
| `PRXQuantum-Manuscript.pdf` | [x] | 44 pp; 43 pp baseline + one page of explicit derivations |
| `manuscript.tex` | [x] | self-contained source; compiles in a clean directory |
| `references.bib` | [x] | 33 entries; 33/33 cited |
| `Supplemental-Material.pdf` | [x] | 5 pp; finite LP, numerical specification, verification records |
| `Final-Mathematical-Audit.md` | [x] | two reported items + core theorem audit |
| `Equation-12-Repair.md` | [x] | full Eq. (12) derivation |
| `Theorem-42-Repair.md` | [x] | full conditional-amplitude derivation |
| `Final-Theorem-Verification-Matrix.md` | [x] | statuses |
| `Final-Revision-Report.md` | [x] | final report and ten answers |
| `P0-P3-Completion-Matrix.md` | [x] | all task items + 12 criteria |
| `Changes-Diff.md` | [x] | v3.0.1 → v3.0.2 semantic table + diff |
| `Cover-Letter.md` | [x] | ORCID; derivation note; referees |
| `AI-Disclosure.md` | [x] | Codex vs DeepSeek distinction |
| `Data-Availability.md` | [x] | v3.0.2 release; no experimental data |
| `Popular-Summary.md` | [x] | nontechnical summary |
| `Novelty-Comparison.md` | [x] | closest prior art + recent PRX Quantum |
| `reproduction-code/` | [x] | six scripts, run instructions, supplement |
| `numerical-data/` | [x] | CSVs, four figures, Figure 4 LP points, supplement |

---

## 3. Mathematical status

| Result | Status | Basis |
|---|---|---|
| Eq. (12) | **VERIFIED** | \(F=\eta[r\ket0\bra0+(1-r)\ket1\bra1]\); derivation added; baseline already correct |
| Eq. (13) | **VERIFIED** | \(g(e)=\eta[r+(1-2r)e]\); consistent |
| Figure 1 | **VERIFIED** | regenerated; boundary assertions; CSV hash unchanged |
| Theorem 4.2 conditional amplitude | **VERIFIED** | \(H/(s\sqrt L)\); full normalization derivation; baseline already correct |
| Theorem 4.2 conditional energy | **VERIFIED** | \(\Theta(\min\{m+1,\epsilon^{-2}\})\) |
| Theorem 4.2 joint energy | **VERIFIED** | \(\Theta(\min\{m+1,\sqrt{\log(1/\epsilon)}\})\) |
| Lemma 4.1 | **VERIFIED** | block inverse; \(BR=RB=I\) |
| Appendix H, Lemma H.1 | **VERIFIED** | v3.0.1 repair preserved |
| Theorem 2.1 | **VERIFIED** | Appendix A |
| Theorem 2.2 | **VERIFIED** | Appendix B |
| Theorem 2.3 | **VERIFIED** | Appendix C |
| Theorem 4.1 | **VERIFIED** | §4.1 |
| Theorem 5.1 | **VERIFIED** | §5.1 |
| Theorem 5.2 | **VERIFIED** | Appendix D |
| Theorem 5.3 | **VERIFIED** | Appendix E |
| Theorem H.1 | **VERIFIED** | Appendix H |
| Numerical claims | **VERIFIED** | six scripts; CSV hashes; LP |
| Physical-device claims | **PLAUSIBLE** | model-level; no device data |
| Novelty | **PARTIALLY PRIOR** | see `Novelty-Comparison.md` |

**The two reported erroneous forms are not present in the baseline.** The baseline already has the
correct forms; the final LaTeX adds explicit derivations. No formula, theorem statement, constant,
or numerical value changed.

No theorem was weakened. No new assumption was added. No counterexample to a stated theorem was
found.

---

## 4. Compilation and consistency

- [x] `PRXQuantum-Manuscript.pdf` compiles from `manuscript.tex` with Tectonic 0.16.9.
- [x] `Supplemental-Material.pdf` compiles from `supplement.tex` (5 pp).
- [x] No undefined references or citations; no BibTeX errors.
- [x] Theorem numbers: 2.1–2.3, 4.1–4.2, 5.1–5.3, H.1; Lemma H.1; Eq. (12).
- [x] The PDF is compiled from the v3.0.2 source, not from the v3.0.1 PDF.
- [x] `manuscript.tex` is self-contained; `references.bib` and `figures/` are the only dependencies.

---

## 5. Numerical reproduction

- [x] Six scripts exit 0 in ~25 s.
- [x] CSVs byte-identical: `E772CAB6…`, `F0F76076…`.
- [x] Figures 1–4 regenerate.
- [x] 60-digit recomputation of the headline numbers; independent LP.
- [x] Figure 1 Eq. (12) boundary assertions pass.
- [x] Figure 4 three LP optima: 5 calls `0.4083796698890241`; 10 calls `0.3465811146847281`;
  20 calls `0.2774406243974477`.
- [x] Reproduction archive: `reproduction-code-and-data-v3.0.2.zip`, SHA-256
  `EDE19D369B63657C0C96925EC3E13F9185B55BC11DAB5198BC2C4CED0EC1FAC8`.

---

## 6. References, data, and GitHub

- [x] 33 references; 33/33 cited; DOIs/arXiv verified.
- [x] All cited keys have entries; no uncited entries.
- [x] Data Availability Statement present; no experimental data.
- [x] ORCID included in the manuscript, supplement, cover letter, DAS, and AI disclosure.
- [x] GitHub release v3.0.2: tag `v3.0.2`, asset `reproduction-code-and-data-v3.0.2.zip`.
- [x] v3.0.0 and v3.0.1 retained as historical releases; v3.0.2 is the final submission version.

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
5. **Length and technical density**: 44 pp.
6. **The zero-budget jump** may be viewed as a model artifact of the opportunity curve.

**Mitigation.** The prior-art relation is stated explicitly; no “first/breakthrough/universal”
language; exact statements separated from order statements and numerical benchmarks; the
assumption counterexamples are included; the cover letter is bounded.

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

**READY FOR PRX QUANTUM SUBMISSION (v3.0.2).**

All twelve acceptance criteria are met: Eq. (12) is correct and derived; Eq. (13) is consistent;
Figure 1 is regenerated; Theorem 4.2's conditional-amplitude proof is correct and derived; the
joint/conditional energy bounds hold; the Appendix H repair is preserved; no core theorem has an
unresolved fatal gap; all figures/numerics reproduce; the literature and submission norms are
correct; LaTeX compiles; the PDF, source, and supplement are consistent; the AI disclosure is
accurate.

Residual risks in §7 are editorial/scope risks, not unresolved mathematical defects.

**If the author or editors require a broader unified claim, the verdict would become NOT READY:**
the paper does not unify the instrument and amplifier parts, does not characterize the full
exponent region, and does not remove the trace-matching/frontier-readability assumptions. No such
claim was added.
