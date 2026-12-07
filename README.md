# PRXQuantum-Final — Final Submission Package (v3.0.1)

**Paper:** *Energy-constrained certification of monitored quantum dynamics*
**Author:** Yue Wang, Sichuan University
**ORCID:** [0009-0003-9619-2827](https://orcid.org/0009-0003-9619-2827)
**Version:** v3.0.1 (final mathematical repair of v3.0.0)
**Date:** 7 December 2026

---

## 1. What this package is

This is the final PRX Quantum submission package. It repairs the v3.0.0 Lemma H.1 low-variance
proof error, re-verifies Theorem H.1 and Theorem 4.2, rechecks all core theorems, and produces the
final manuscript, Supplemental Material, audit records, reproduction package, and submission
materials.

**Final verdict:** **READY FOR PRX QUANTUM SUBMISSION (v3.0.1)** under the task's ten acceptance
criteria. The PRX Quantum editorial fit is **plausible but not assured**; see
`Submission-Checklist.md` §7.

---

## 2. Main deliverables

| File | Description |
|---|---|
| `PRXQuantum-Manuscript.pdf` | paper, 43 pp including appendices |
| `manuscript.tex` | self-contained LaTeX source |
| `references.bib` | 33 references, 33/33 cited |
| `Supplemental-Material.pdf` | Supplemental Material, 5 pp |
| `figures/` | four vector figures |

## 3. Mathematical audit

| File | Description |
|---|---|
| `Lemma-H1-Repair.md` | the v3.0.0 error and the full H.1 repair |
| `Theorem-H1-Verification.md` | converse, attainment, strict advantage, four benchmarks |
| `Theorem-42-Verification.md` | block inverse and energy orders |
| `Final-Mathematical-Audit.md` | P0-1–P0-4 and core theorem audit |
| `Final-Theorem-Verification-Matrix.md` | final status matrix |

## 4. Revision and submission records

| File | Description |
|---|---|
| `Final-Revision-Report.md` | what changed and why |
| `Changes-Diff.md` | v3.0.0 → v3.0.1 semantic table + unified diff |
| `P0-P3-Completion-Matrix.md` | all task items and acceptance criteria |
| `Cover-Letter.md` | PRX Quantum cover letter, ORCID, repair note |
| `AI-Disclosure.md` | Codex vs DeepSeek distinction |
| `Data-Availability.md` | APS-compatible DAS |
| `Submission-Checklist.md` | official requirements, files, fit/desk-rejection risks |
| `Novelty-Comparison.md` | closest prior art + recent PRX Quantum |
| `Popular-Summary.md` | nontechnical summary |

## 5. Reproduction

| Directory/file | Description |
|---|---|
| `reproduction-code/` | six Python scripts, run instructions, supplement |
| `numerical-data/` | CSVs, four figure PDFs, Figure 4 LP points, supplement |
| `reproduction-instructions.md` | commands, hashes, Figure 4 checks |

The release archive is `reproduction-code-and-data-v3.0.1.zip`, SHA-256
`105C7286AA28FD92CFA0F7AE07A79B6FE3F2F5D7FE955294F4E2D81A87597CB8`.

## 6. Build

```powershell
tectonic --keep-logs manuscript.tex
tectonic --keep-logs manuscript/supplement.tex
```

The audit used Tectonic 0.16.9. The delivered PDF is compiled from `manuscript.tex`.

## 7. GitHub

- Repository: <https://github.com/Expwy9264/monitored-quantum-dynamics>
- Release v3.0.1: <https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1>
- Tag `v3.0.1` (commit `9770562`); asset `reproduction-code-and-data-v3.0.1.zip`
- v3.0.0 is retained as a historical release with the pre-repair Appendix H.

## 8. Key correction

The v3.0.0 Lemma H.1 proof inferred \(\sum_t f(e_t)=o(M)\) from \(V<M^{4/3}\), which is false
because \(M^{4/3}/M\to\infty\). v3.0.1 splits at \(V=M^{3/4}\):

- \(V<M^{3/4}\): \(\sum_t f(e_t)<c_2M^{3/4}=o(M)\); a Hellinger-affinity bound gives
  \(R_M\ge\frac12e^{-2\sum_t f(e_t)}=e^{-\sum_t f(e_t)-o(M)}\).
- \(V\ge M^{3/4}\): Berry–Esseen error \(O(M^{-1/8})\); the window
  \(\Delta_M=\sqrt{V\log M}=o(M)\) has probability at least \(1/3\); the change of measure gives
  the same bound.

The theorem statement is unchanged. No theorem was weakened; no new assumption was added.
