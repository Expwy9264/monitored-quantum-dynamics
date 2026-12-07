# P0–P3 Completion Matrix — Final PRX Quantum Submission (v3.0.1)

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Version:** v3.0.1 (final mathematical repair of v3.0.0)
**Date:** 7 December 2026
**Folder:** `PRXQuantum-Final/`

Status legend: **DONE** = completed and verified; **DONE-WITH-CAVEAT** = completed with a stated
limitation; **PARTIAL** = some work remains; **NOT DONE** = not attempted.

---

## 1. P0 — mathematical repair and verification

| Item | Task | Status | Evidence |
|---|---|---|---|
| **P0-1** | Repair Lemma H.1: the \(V<M^{4/3}\) low-variance inference is invalid. Check the \(M^{3/4}\) split, Hellinger bound, Berry–Esseen uniformity, tilted means, variance bounds, window probability, \(\Delta_M\), change of measure, uniform \(o(M)\), simpler proof. | **DONE** | `Lemma-H1-Repair.md`; Appendix H; split \(V<M^{3/4}\); Hellinger low-variance; Berry–Esseen \(M^{-1/8}\) high-variance. |
| **P0-2** | Re-prove Theorem H.1: converse, Jensen direction, envelope, per-round vs total budget, attainability, integer rounding, cyclic shift, seed known, strict advantage for all time-sharing distributions. | **DONE** | `Theorem-H1-Verification.md`; Appendix H; point-mass case; replacement rounding; cyclic shift; strictness via compactness. |
| **P0-3** | Audit adaptive-advantage claims: fixed-energy independent probe, deterministic schedule, randomized time sharing, adaptive history-dependent. | **DONE** | `Final-Mathematical-Audit.md` §3; Appendix B.2; §6.3; four benchmark classes; strongest benchmark. |
| **P0-4** | Final recheck of Theorem 4.2: domains/ranges, HS bound, finite inverse, Neumann, block inverse, two-sided identities, constants, horizon/tolerance uniformity, conditional/joint energy. | **DONE** | `Theorem-42-Verification.md`; Lemma 4.1; explicit \(B_\psi R=RB_\psi=I\); constants \(q,c\); energy orders. |
| **Core theorems** | Recheck Theorems 2.1, 2.2, 2.3, 4.1, 4.2, 5.1, 5.2, 5.3, H.1. | **DONE** | `Final-Theorem-Verification-Matrix.md`; all **VERIFIED**. |

---

## 2. P1 — literature, novelty, PRX Quantum positioning

| Item | Status | Evidence |
|---|---|---|
| Compare with the closest prior art (Huang–Lami–Wilde 2024; Huang–Lami–Singh–Wilde 2026; Hsu–Wang 2025; Nitinawarat 2013; Salek 2022; Wilde 2020). | **DONE** | `Novelty-Comparison.md`; `Submission-Checklist.md` §7. |
| Verify bibliographic data and DOIs. | **DONE** | `references.bib` (33 entries); all cited. |
| Compare recent PRX Quantum papers (bosonic metrology, adaptive measurement, channel discrimination, instruments). | **DONE** | `Novelty-Comparison.md`; 6 recent PRX Quantum papers. |
| Honest PRX Quantum fit assessment and desk-rejection risks. | **DONE** | `Submission-Checklist.md` §7; `Novelty-Comparison.md` §4. |
| No overclaim; distinguish exact / order / numerical. | **DONE** | Abstract, Introduction, §6; no “first/breakthrough/universal”. |

---

## 3. P2 — editing and structure

| Item | Status | Evidence |
|---|---|---|
| Abstract highlights instrument reduction, roundwise constraints, binary exponent, zero-budget jump, bosonic frontier, finite LP. | **DONE** | `manuscript.tex` abstract. |
| Introduction highlights Energy → Opportunity → Evidence and mathematical independence. | **DONE** | `manuscript.tex` Introduction. |
| Section 6 keeps what is proved / model-specific / numerical / limitations / prior work; removes repeated internal-audit prose. | **DONE** | `sec-scope.tex` §6. |
| Proofs: lemmas/propositions; technical details in appendices. | **DONE** | Appendices A–H; Lemmas B.2, C.1–C.3, D.1–D.3, H.1–H.2; Lemma 4.1. |
| Physical implementation caveats; no experimental claim. | **DONE** | §5.4–5.5; model-level operation list. |

---

## 4. P3 — submission materials and numerics

| Item | Status | Evidence |
|---|---|---|
| `PRXQuantum-Manuscript.pdf` | **DONE** | 43 pp. |
| `manuscript.tex` | **DONE** | self-contained; compiles in a clean directory. |
| `references.bib` | **DONE** | 33 entries; 33/33 cited. |
| `Supplemental-Material.pdf` | **DONE** | 5 pp; finite LP, numerical specification, verification records. |
| `Cover-Letter.md` | **DONE** | ORCID; v3.0.1 repair note; prior art; referees; no overclaim. |
| `AI-Disclosure.md` | **DONE** | Codex v1.1.0; DeepSeek Harness v2/v3 and final repair; exact build not recorded. |
| `Data-Availability.md` | **DONE** | v3.0.1 release; no experimental data. |
| `Submission-Checklist.md` | **DONE** | official requirements; files; math status; PRX fit; verdict. |
| `reproduction-code/` | **DONE** | six scripts; run instructions; supplement. |
| `numerical-data/` | **DONE** | CSVs, four figures, Figure 4 LP points, supplement. |
| `reproduction-instructions.md` | **DONE** | commands, expected hashes, Figure 4 check. |
| GitHub release v3.0.1 | **DONE** | tag `v3.0.1`; asset `reproduction-code-and-data-v3.0.1.zip`; SHA-256 `105C7286…`. |

---

## 5. Final acceptance criteria

| # | Criterion | Status | Note |
|---|---|---|---|
| 1 | Lemma H.1 completely repaired. | **PASS** | `Lemma-H1-Repair.md`; \(M^{3/4}\) split + Hellinger low-V. |
| 2 | Theorem H.1 completely verified. | **PASS** | `Theorem-H1-Verification.md`. |
| 3 | All adaptive strict-advantage claims supported. | **PASS** | four benchmark classes; boundary cases stated. |
| 4 | Theorem 4.2 passes final verification. | **PASS** | `Theorem-42-Verification.md`. |
| 5 | No unresolved fatal gap in the other core theorems. | **PASS** | `Final-Theorem-Verification-Matrix.md`; 9/9 VERIFIED. |
| 6 | All figures and numerics reproduce. | **PASS** | six scripts; CSV hashes; Figure 4 LP points. |
| 7 | Literature and submission norms correct. | **PASS** | 33 refs; official requirements; ORCID. |
| 8 | AI Disclosure accurate. | **PASS** | Codex vs DeepSeek distinction; exact build not recorded. |
| 9 | LaTeX compiles successfully. | **PASS** | 43 pp; 5 pp supplement; no undefined refs. |
| 10 | PDF, source, and supplement consistent. | **PASS** | flat source compiles to the delivered PDF. |

---

## 6. Final verdict

**READY FOR PRX QUANTUM SUBMISSION (v3.0.1).**

All ten acceptance criteria are met. The one genuine mathematical error in v3.0.0 (the Lemma H.1
low-variance inference) is repaired; Theorem H.1 and all core theorems are verified; the numerical
results reproduce; the AI disclosure is accurate; the source compiles; the supplement is
consistent.

Residual risks are editorial/scope risks, not unresolved mathematical defects: partial novelty
relative to Huang–Lami–Wilde 2024 and Hsu–Wang 2025; restrictive assumptions (trace matching,
frontier readability, fresh environments, finite support); two mathematically independent parts;
no experiment; 43-page length. See `Submission-Checklist.md` §7.
