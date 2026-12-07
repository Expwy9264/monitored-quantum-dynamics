# Final Revision Report — v3.0.1

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics*
**Author:** Yue Wang, Sichuan University
**ORCID:** [0009-0003-9619-2827](https://orcid.org/0009-0003-9619-2827)
**Version:** v3.0.1 (final mathematical repair of v3.0.0)
**Date:** 7 December 2026
**Folder:** `PRXQuantum-Final/`

---

## 1. What this revision does

This is the final targeted repair of the paper. It does four things:

1. Repairs the **Lemma H.1** low-variance proof error in Appendix H.
2. Re-verifies **Theorem H.1** and every adaptive-advantage statement that depends on it.
3. Re-verifies **Theorem 4.2** and the other core theorems.
4. Produces the final PRX Quantum manuscript, Supplemental Material, audit records, reproduction
   package, and submission materials.

It does **not** rewrite the paper, add a new research direction, or change the theorem statements.

---

## 2. The mathematical error and the repair

### 2.1 The error

The v3.0.0 Lemma H.1 proof split at \(V=M^{4/3}\). In the low-variance case \(V<M^{4/3}\), it used

\[
\sum_t f(e_t)\le c_2V<c_2M^{4/3}=o(M).
\]

The last equality is false: \(M^{4/3}/M=M^{1/3}\to\infty\). \(V\) can be of order \(M\), and then
\(\sum_t f(e_t)\) is not necessarily \(o(M)\). The subsequent “trivial bound” was not justified.

### 2.2 The repair

Split at \(V=M^{3/4}\).

**Low variance \(V<M^{3/4}\):**

\[
\sum_t f(e_t)\le c_2V<c_2M^{3/4}=o(M).
\]

Let \(H_M\) be the Hellinger affinity. Then

\[
H_M=\mathbb E_0[e^{L_M/2}]
=\prod_t(1-a_t+a_tR(1/2))
=e^{-\sum_tC_{a_t}(1/2)}
\ge e^{-\sum_tf(e_t)}.
\]

The optimal sum error satisfies

\[
R_M=1-\mathrm{TV}(P_0,P_1)
\ge1-\sqrt{1-H_M^2}
\ge\frac12H_M^2
\ge\frac12e^{-2\sum_tf(e_t)}
=e^{-\sum_tf(e_t)-o(M)}.
\]

No tilted CLT is used in this case.

**High variance \(V\ge M^{3/4}\):** the product tilted law at the common \(s_\ast\) has mean zero.
Berry–Esseen gives

\[
\sup_x\Bigl|\mathbb P_\ast\Bigl\{\frac{L_M}{\sqrt V}\le x\Bigr\}-\Phi(x)\Bigr|
\le C_{\rm BE}M_0^3M^{-1/8}.
\]

The window \(\Delta_M=\sqrt{V\log M}=o(M)\) has probability at least \(1/3\). The change of
measure gives

\[
R_M\ge\frac13e^{-\sum_tf(e_t)-s_\ast\Delta_M}
=e^{-\sum_tf(e_t)-o(M)}.
\]

The two cases are exhaustive; all constants are uniform over sequences. The conclusion (H.1) is
unchanged.

### 2.3 What was not changed

- **No theorem statement was weakened.**
- **No new assumption was added.**
- The only theorem-level qualifications are the boundary cases already implicit in
  \(0<g(E)<a_\star\): no strict advantage at \(g(E)=0\) or \(g(E)=a_\star\); \(E=0\) is the
  zero-budget case.

---

## 3. Theorem H.1 and the adaptive advantage

Theorem H.1 is re-verified:

- **Converse:** Lemma H.1 uniformly in the seed; Jensen for the convex exponential; envelope at
  the actual average energy; per-round budget; \(R_M\ge e^{-M\widehat f(E)-o(M)}\).
- **Attainability:** point-mass case; two-point time sharing; integer rounding; replace one
  \(e_+\) by \(e_-\) if the average exceeds \(E\); random cyclic shift; per-round expected energy
  \(\le E\); Chernoff at \(s_\ast\).
- **Strict advantage:** the envelope is attained; at least one positive-energy component; strict
  inequalities survive the mixture; \(\widehat f(E)<\min\{\Gamma_0,\Gamma_1\}\) for
  \(0<g(E)<a_\star\).

The four benchmark classes are now explicit:

| Class | Best exponent | Relation |
|---|---|---|
| Fixed-energy independent probe | \(f(E)=C_{g(E)}(s_\ast)\) | \(\le\widehat f(E)\) |
| Deterministic preselected schedule | \(\le\widehat f(E)\) | average of \(f(e_t)\) |
| Randomized time sharing | \(=\widehat f(E)\) | Theorem H.1 |
| Adaptive | \(=\min\{\Gamma_0,\Gamma_1\}\) | Theorem 2.2 |

The adaptive exponent is strictly larger than all three preselected benchmarks for
\(0<g(E)<a_\star\). The v3.0.0 sentence “the envelope is no larger than \(C_{g(E)}(s_\ast)\)” was
wrong in direction; it is now \(\widehat f(E)\ge f(E)\).

---

## 4. Theorem 4.2

Theorem 4.2 is re-verified:

\[
B_\psi=\begin{pmatrix}T&0\\G&D\end{pmatrix},
\]

with \(T=\psi_0(I+N)\), \(N^{L_0}=0\), \(T^{-1}=\psi_0^{-1}\sum_{j=0}^{L_0-1}(-N)^j\);
\(D=\psi_0I_Q+QK_\psi Q\), \(\|QK_\psi Q\|_{\rm HS}\le\sqrt c/2\), Neumann series,
\(\|D^{-1}\|\le2/\sqrt c\); \(G=QK_\psi P\), \(\|G\|\le J_q\). The block inverse satisfies
\(B_\psi R=RB_\psi=I\). The constants depend only on \(q,c\). The conditional energy is
\(\min\{m+1,\epsilon^{-2}\}\); the joint energy is \(\min\{m+1,\sqrt{\log(1/\epsilon)}\}\), with
the joint frontier a two-sided bound of fixed additive width.

No change to the theorem statement.

---

## 5. Other core theorems

Theorems 2.1, 2.2, 2.3, 4.1, 5.1, 5.2, 5.3 are rechecked and remain **VERIFIED** under their
stated assumptions. The details are in `Final-Theorem-Verification-Matrix.md`.

No new error was found in these proofs. The only changes are the H.1 repair, the benchmark
direction correction, the H.1 attainment rounding clarification, and editorial updates.

---

## 6. Textual and submission changes

- **Abstract:** unchanged in substance; highlights the instrument reduction, roundwise budgets,
  exact binary exponent, zero-budget jump, bosonic frontier, and finite LP.
- **Introduction:** adds the explicit “Energy → Opportunity → Evidence” framing while keeping the
  statement that the two parts are mathematically independent.
- **§6:** keeps what is proved / model-specific / numerical / limitations / prior work; removes
  repeated internal-audit prose.
- **ORCID:** added to the manuscript, supplement, cover letter, DAS, and AI disclosure.
- **AI Use Disclosure:** distinguishes OpenAI Codex (original v1.1.0) from DeepSeek Harness
  (v2.0.0/v3.0.0 and the final repair); states that Codex was not used for the final repair.
- **URLs:** updated to v3.0.1.
- **Supplement:** records the H.1 repair and the v3.0.1 release.

---

## 7. Numerical checks

All six scripts were run in a clean directory:

| Script | Exit | Output |
|---|---:|---|
| `audit-count-compression.py` | 0 | stdout |
| `budget_comparison.py` | 0 | stdout |
| `instrument_rates.py` | 0 | CSV + figure |
| `reproduce.py` | 0 | figures |
| `positive_background.py` | 0 | CSV |
| `generate_positive_figure.py` | 0 | figure |

CSV hashes:

- `instrument-rates.csv`: `E772CAB69A590BD6F55E1B7FFA680DF18044ED0E150AC04E9368D584BA3BE54B`
- `positive_background_results.csv`: `F0F76076A16912D1137D6D68361E79E65675562F52E09A3D2AA857779FD191D2`

Figure 4 LP optima:

| Calls | Optimal Bayes risk |
|---:|---:|
| 5 | `0.4083796698890241` |
| 10 | `0.3465811146847281` |
| 20 | `0.2774406243974477` |

The numbers are theoretical outputs, not experimental data. No numerical result changed from
v1.1.0/v2.0.0/v3.0.0.

---

## 8. Deliverables and hashes

| File | Size | SHA-256 |
|---|---:|---|
| `PRXQuantum-Manuscript.pdf` | 438,842 | `C5F8156635197065A5D5C03AB70FF645FBC54D81BD1D8512765E4A38B0B655C4` |
| `Supplemental-Material.pdf` | 84,987 | `D6244D368EC3A206836C6CAA0CBF268D99F89B13833923DDEC06F4BDFFAD5455` |
| `reproduction-code-and-data-v3.0.1.zip` | 291,296 | `105C7286AA28FD92CFA0F7AE07A79B6FE3F2F5D7FE955294F4E2D81A87597CB8` |

---

## 9. GitHub

- Repository: <https://github.com/Expwy9264/monitored-quantum-dynamics>
- Release v3.0.1: <https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1>
- Tag: `v3.0.1` (commit `9770562`)
- Asset: `reproduction-code-and-data-v3.0.1.zip`
- SHA-256: `105C7286AA28FD92CFA0F7AE07A79B6FE3F2F5D7FE955294F4E2D81A87597CB8`
- v3.0.0 is retained as a historical release; it contains the pre-repair Appendix H. v3.0.1 is
  the corrected release.

---

## 10. AI disclosure

- **OpenAI Codex** (2026; exact build not recorded): original v1.1.0 assistance only.
- **DeepSeek Harness** (DeepSeek Flash model; exact build not recorded; 7 December 2026):
  v2.0.0/v3.0.0 revisions and the v3.0.1 final repair.
- The final repair was **not** performed by Codex.
- The author set the direction, specified the checks, reviewed the audit records, and is
  responsible for the final text.

Full disclosure: `AI-Disclosure.md`.

---

## 11. Residual risks

These are editorial/scope risks, not unresolved mathematical defects:

1. Partial novelty relative to Huang–Lami–Wilde 2024 and Hsu–Wang 2025.
2. Restrictive assumptions: trace matching, frontier readability, fresh environments, finite
   support.
3. Two mathematically independent parts; no unified theorem.
4. No experiment/device data.
5. 43-page length and technical density.
6. The zero-budget jump may be viewed as a model artifact.

The PRX Quantum fit is **plausible but not assured**; see `Submission-Checklist.md` §7 and
`Novelty-Comparison.md`.

---

## 12. Final verdict

**READY FOR PRX QUANTUM SUBMISSION (v3.0.1).**

The Lemma H.1 error is repaired; Theorem H.1 and Theorem 4.2 are verified; the adaptive
strict-advantage claims are supported against the strongest benchmark; all core theorems have no
unresolved fatal gap; the numerics reproduce; the source compiles; the supplement is consistent;
the AI disclosure is accurate.

The only remaining work is administrative: author approval of the final text and the APC route,
plus optional production-format conversion.
