# AI Use Disclosure

**Manuscript:** *Energy-constrained certification of monitored quantum dynamics* (v3.0.2)
**Author:** Yue Wang, Sichuan University
**ORCID:** [0009-0003-9619-2827](https://orcid.org/0009-0003-9619-2827)
**Date:** 7 December 2026

This disclosure follows the APS policy *Appropriate Use of AI Tools*
(<https://journals.aps.org/authors/appropriate-use-ai-tools>). It is intended to appear in the
manuscript under the heading **AI Use Disclosure**, below the Conflicts of Interest statement.

---

## 1. Tools and versions

| Tool | Version / date | Work |
|---|---|---|
| OpenAI Codex | 2026; exact build not recorded | Original v1.1.0 assistance: literature search, mathematical checking, numerical scripts, drafting |
| DeepSeek Harness coding agent | DeepSeek Flash model; exact build not recorded; 2026-12-07 | v2.0.0/v3.0.0/v3.0.1 revisions and the v3.0.2 final submission revision: independent re-derivation, proof auditing, literature verification, numerical reproduction, LaTeX editing |

The exact OpenAI Codex build used for the original v1.1.0 draft was not recorded. The exact
DeepSeek Harness build is not exposed in the session context; the model family and the date are
recorded. No other AI tool was used.

**The final submission revision was not performed by OpenAI Codex.** Codex was used only in the
original v1.1.0 stage. The v2.0.0, v3.0.0, v3.0.1, and v3.0.2 work was performed with DeepSeek
Harness.

---

## 2. How the AI assisted

### OpenAI Codex (original v1.1.0)

Literature searches; developing and checking mathematical arguments for the general-instrument
theorems; analyzing potential counterexamples; writing numerical and plotting scripts; drafting
and revising the original manuscript.

### DeepSeek Harness (v2.0.0, v3.0.0, v3.0.1, and v3.0.2)

- Independent re-derivation of the P0 items and the core theorems.
- Proof auditing and repair, including the v3.0.1 Lemma H.1 repair: the invalid
  \(V<M^{4/3}\) low-variance inference was replaced by a \(V<M^{3/4}\) split with a Hellinger
  low-variance bound and a Berry–Esseen high-variance bound.
- v3.0.2: explicit re-derivation of Eq. (12) from the partial swap and of the conditional
  amplitude \(H/(s\sqrt L)\); boundary checks for \(r=0,1/2\) and the \(m+1\) truncation. No formula
  was changed.
- Re-verification of Theorem H.1 and Theorem 4.2.
- Literature search and DOI/arXiv verification.
- Re-running the six numerical scripts; recomputing the headline numbers and the Figure 4 LP
  points.
- LaTeX editing and preparation of the audit and submission documents.

---

## 3. How the author directed and verified the AI output

The author set the research direction, chose the models and claims, specified the mathematical and
numerical checks, and is responsible for the final text. The author reviewed the audit records
(`Lemma-H1-Repair.md`, `Theorem-H1-Verification.md`, `Theorem-42-Verification.md`,
`Final-Mathematical-Audit.md`, and the verification records in the Supplemental Material) and is
responsible for verifying and approving the final text. The AI output is not a substitute for the
author's judgment: the author is responsible for the manuscript and its conclusions.

---

## 4. What the AI did not do

- It did not invent references. Every reference was verified to exist with a DOI or arXiv ID; the
  one unverifiable unpublished companion (`fisp`) was removed in the earlier revision.
- It did not fabricate experimental data or device performance. The physical-implementation
  paragraphs are model-level operation lists; no integrated-device data are claimed.
- It did not generate images. The figures are Matplotlib plots from the numerical models.
- It did not change the author, affiliation, or authorship order.
- It did not claim that the author personally checked every line. The author is responsible for
  verifying and approving the final text.

---

## 5. Limitations

The AI cannot guarantee the absence of errors. The most intricate points for a human referee are:

- the third-candidate term of Theorem 2.3;
- the uniform Berry–Esseen constant and the Hellinger low-variance step in Lemma H.1;
- the strict-advantage argument for all time-sharing distributions in Theorem H.1;
- the block inverse and the joint/conditional energy orders in Theorem 4.2.

The audit records document the independent re-derivations and the numerical reproduction, but they
are not a substitute for peer review.

---

## 6. Statement for the manuscript

> **AI Use Disclosure.** The author set the research direction, chose the models and claims, and is
> responsible for the final text. OpenAI Codex (2026; exact build not recorded) assisted with
> literature searches, mathematical checking, numerical scripts, and drafting of the original
> v1.1.0 manuscript. The v2.0.0/v3.0.0/v3.0.1 revisions and the final v3.0.2 submission revision
> reported here used a DeepSeek Harness coding agent (DeepSeek Flash model; exact build not
> recorded; 7 December 2026) for independent re-derivation, proof auditing, literature
> verification, numerical reproduction, and LaTeX editing; OpenAI Codex was not used for the final
> submission revision. The author
> specified the checks, reviewed the audit records, and is responsible for verifying and approving
> the final text. The figures were plotted with Matplotlib from numerical calculations based on the
> theoretical models. No experimental data or AI image-generation tools were used. The author takes
> responsibility for the manuscript and its conclusions.
