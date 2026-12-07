# monitored-quantum-dynamics — v3.0.2

**Paper:** *Energy-constrained certification of monitored quantum dynamics*
**Author:** Yue Wang, Sichuan University
**ORCID:** [0009-0003-9619-2827](https://orcid.org/0009-0003-9619-2827)
**Version:** v3.0.2 (final submission revision of v3.0.1)
**Date:** 7 December 2026

---

## 1. What this package is

This is the final PRX Quantum submission package. It independently re-derives and checks the two
items flagged by the full review (Eq. (12) in Section 2.4 and the conditional-amplitude bound in
Theorem 4.2), checks all downstream dependencies, preserves the v3.0.1 Appendix H repair, and
produces the final manuscript, supplement, audit records, reproduction package, and submission
materials.

**Important:** the two erroneous forms quoted by the review are **not present** in the current
43-page baseline. The baseline already has the correct forms. The final LaTeX adds explicit
derivations; no formula, theorem statement, constant, or numerical value changed.

**Final verdict:** **READY FOR PRX QUANTUM SUBMISSION (v3.0.2)** under the task's twelve acceptance
criteria. The PRX Quantum editorial fit is **plausible but not assured**; see
`Submission-Checklist.md` §7.

---

## 2. Main deliverables

| File | Description |
|---|---|
| `PRXQuantum-Manuscript.pdf` | paper, 44 pp (43 pp baseline + one page of explicit derivations) |
| `manuscript.tex` | self-contained LaTeX source |
| `references.bib` | 33 references, 33/33 cited |
| `Supplemental-Material.pdf` | Supplemental Material, 5 pp |
| `figures/` | four vector figures |

## 3. Mathematical audit

| File | Description |
|---|---|
| `Equation-12-Repair.md` | full derivation of \(F=\eta[r\ket0\bra0+(1-r)\ket1\bra1]\), boundaries, Theorem 2.2, Figure 1 |
| `Theorem-42-Repair.md` | full normalization derivation of \(H/(s\sqrt L)\), \(L\) choice, \(m+1\) truncation, joint/conditional energy |
| `Final-Mathematical-Audit.md` | overarching audit |
| `Final-Theorem-Verification-Matrix.md` | final status matrix |

## 4. Revision and submission records

| File | Description |
|---|---|
| `Final-Revision-Report.md` | what changed, hashes, ten answers |
| `P0-P3-Completion-Matrix.md` | all task items and 12 acceptance criteria |
| `Changes-Diff.md` | v3.0.1 → v3.0.2 semantic table + unified diff |
| `Cover-Letter.md` | PRX Quantum cover letter, ORCID, derivation note |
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
| `reproduction-instructions.md` | commands, hashes, Eq. (12) and Figure 4 checks |

The release archive is `reproduction-code-and-data-v3.0.2.zip`, SHA-256
`EDE19D369B63657C0C96925EC3E13F9185B55BC11DAB5198BC2C4CED0EC1FAC8`.

## 6. Final hashes

| File | Size | SHA-256 |
|---|---:|---|
| `PRXQuantum-Manuscript.pdf` | 441,059 | `7620B947CCD054063349F6AF2B40BF60CBA3887A99126A645A4D64690B18E70A` |
| `Supplemental-Material.pdf` | 86,897 | `59817F956FA7B5BFCCFAE7C55606C6B56B7E3183226837A72CC7311C0BC9DF53` |
| `reproduction-code-and-data-v3.0.2.zip` | 293,517 | `EDE19D369B63657C0C96925EC3E13F9185B55BC11DAB5198BC2C4CED0EC1FAC8` |

## 7. GitHub

- Repository: <https://github.com/Expwy9264/monitored-quantum-dynamics>
- Release v3.0.2: <https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.2>
- Asset: `reproduction-code-and-data-v3.0.2.zip`
- v3.0.0 and v3.0.1 remain historical releases.

## 8. Key checks

- Eq. (12): \(F=\eta[r\ket0\bra0+(1-r)\ket1\bra1]\); \(g(e)=\eta[r+(1-2r)e]\); \(g(0)=\eta r\),
  \(g(1)=\eta(1-r)\), \(g(0)=g(1)=\eta/2\) at \(r=1/2\).
- Theorem 4.2: \(|\langle k|y\rangle|=L^{-1/2}\); \(\|v\|\ge1/H\);
  \(|\langle\phi|B_\psi|k\rangle|\le H/\sqrt L\); divide by \(\|B_\psi|k\rangle\|\ge s\) gives
  \(H/(s\sqrt L)\); \(L=\lceil(H/(s\epsilon))^2\rceil\); \(m+1\) truncation.
- Appendix H: \(V=M^{3/4}\) split, Hellinger low-variance, Berry–Esseen high-variance; preserved.
- No theorem was modified, weakened, or deleted.
