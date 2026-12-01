# 04 · Preliminaries & Method Writing Guide (CS / CV / RL)

A top-venue Method section lets an expert reviewer verify **correctness, novelty delta, and reproducibility** in one clean pass — without drowning in unmotivated equations or hunting through prose to separate prior art from your contributions.

---

## 1. Before Writing: Pipeline Sketch → Module Table

Before drafting prose:
1. Sketch the **Method Overview / Pipeline figure (Fig. 2)** first; align your 2–4 Method subsections 1-to-1 with the blocks in that diagram.
2. For each module, fill in three facts: **(a) Need** (exact problem solved), **(b) Mechanism** (data structure + forward computation + equation), and **(c) Property** (why it works / what guarantee or advantage it provides).
3. **Section Title**: Prefer naming the section after your method or core idea (e.g., `\section{Mip Gaussian Splatting}`, used by >50% of award papers) over a generic `\section{Method}`.

---

## 2. Preliminaries & Problem Formulation (When & How)

- **When to include**: Include a dedicated `Preliminaries` / `Problem Formulation` subsection when (a) your method modifies a canonical framework (3DGS, Diffusion/Flow Matching, MDP/RLHF, Transformer attention), or (b) notation is non-trivial.
- **Review ONLY What You Change**: Open by announcing *why* this review is needed (*"We first review off-policy actor-critic updates to isolate where value overestimation arises."*). Never copy textbook background that plays no role in your derivation.
- **Just-in-Time Notation**: Define each symbol **once** at first use, right where it is needed. Keep symbols 100% consistent across prose, equations, Algorithm boxes, and figures. For symbol-heavy papers, add a compact Notation Table in the Appendix.
- **RL-Specific Formulation Rigor**:
  - Explicitly define the MDP $\mathcal{M} = (\mathcal{S}, \mathcal{A}, P, r, \gamma)$ (or POMDP with observation space $\mathcal{O}$ / contextual bandit / Markov game for MARL).
  - Unambiguously state the interaction regime: **online / offline / offline-to-online**, **on-policy / off-policy**, **model-free / model-based**, **deterministic / stochastic dynamics**, and whether evaluation is single-task or multi-task.
- **CV-Specific Formulation Rigor**:
  - Explicitly specify input/output tensors, coordinate frames (camera vs. world coordinates, intrinsics/extrinsics), and exact supervision available during training vs. inference.

---

## 3. The Five Method Moves (M1–M5)

### M1 · Operational Opener & Overview (1 Paragraph)
State the task in operational terms (`Input → Output`), name the 2–3 core components, point to the overview diagram (`Fig. 2`), and give a 1-sentence roadmap of the subsections.

### M2 · Explicit Delta Over Base Method
If extending an existing method (e.g., PPO, SAC, 3DGS, DiT), explicitly state **what stays identical** and **what exact delta you introduce**. Reviewers immediately penalize methods where prior work and new contributions are blurred together.

### M3 · Module Subsections: `Need → Mechanism → Property`
Structure every module subsection identically:
1. **Need (Topic Sentence)**: Open with the exact failure or sub-problem this module solves (linking back to Intro, or to a side effect created by the preceding module).
2. **Mechanism (Representation + Forward Flow + Equations)**: Define the representation/network first, then walk the forward pass in strict execution order (`Given X, we first ..., then ..., producing Y`).
3. **Property & Intuition**: **Equations carry the mechanism; prose carries the reason.** Immediately after every key equation, write 1 sentence explaining its intuition or effect (*"Intuitively, this term penalizes..."*, *"Notice that as $\beta \to 0$, Eq. (4) recovers..."*).

### M4 · Objective, Optimization, Inference & Pseudocode
- Present the full training objective with every loss term motivated (and weighting coefficients symbolically named; numeric values go to Setup/Appendix).
- Clearly distinguish **trainable vs. frozen parameters**, **training vs. inference procedures**, and stop-gradient (`sg[·]`) boundaries.
- **Algorithm Box (Mandatory for RL & iterative CS algorithms)**: Provide clean pseudocode (`algorithm2e` / `algorithmic`) showing loop structure, replay buffer sampling, target network updates, and exact gradient steps.

### M5 · Ruling Out Obvious Alternatives & Theoretical Analysis (Where Applicable)
- **Preempt the Obvious Alternative**: When a reviewer will immediately ask *"Why not just do simpler trick Z?"*, address it in 1–2 sentences with a concrete technical reason (*"A natural alternative is [Z]; however, [Z] suffers from [variance / $O(N^2)$ cost / bias], as verified in Sec. 4.3."*).
- **Theory Hygiene (ICML / NeurIPS / ICLR)**:
  - Separate formal `Assumption`, `Lemma`, `Theorem`, `Proposition` environments from informal intuition.
  - Discuss whether every Assumption is realistic in practice (avoid vacuous theorems).
  - State the Theorem cleanly in the main body, follow with a 2–4 sentence **Proof Sketch / Takeaway**, and point to the full proof in the Appendix (`\cref{app:proof_thm1}`).
- **Complexity Statement**: Include asymptotic time/memory complexity (e.g., $O(N \log N)$ vs. $O(N^2)$) whenever efficiency is a claim.

---

## 4. Method Purity Rules (Hard Boundaries)

- **No Hyperparameters or Implementation Plumbing**: Layer counts, learning rates, AdamW betas, batch sizes, training steps, and GPU specs belong in **Experiments → Implementation Details** or the **Appendix** (unless the architecture/schedule itself is the core contribution).
- **No Results Inside Method**: Keep empirical comparisons out of Method; use compact forward pointers (`"we ablate this choice in Sec. 4.3"`).
- **Zero Invented Mechanisms**: If the user's notes omit an equation, loss weight, or architecture step, insert `\TODO{describe exact equation/mechanism}` and ask—never fabricate plausible math.
- **Tense & Voice**: Present tense throughout; `"we"` for design decisions, method name as subject for what the system computes.

---

## 5. Method Checklist

- [ ] Overview paragraph states input, output, components, Fig. 2 pointer, and subsection map.
- [ ] Every Intro claim maps to a Method subsection; no unmotivated orphan modules.
- [ ] Every subsection opens with the problem it solves (`Need → Mechanism → Property`).
- [ ] Every key equation is immediately followed by an intuition/meaning sentence.
- [ ] Delta over base framework is explicit; obvious simpler alternative is ruled out with a technical reason.
- [ ] RL papers: MDP/regime formally defined + clean Algorithm pseudocode box.
- [ ] Theory papers: Assumptions explicit and discussed; proof sketch in main text; full proof linked in Appendix.
- [ ] Every symbol defined once; 100% consistent across text, equations, pseudocode, and figures.
- [ ] No hyperparameters/GPU details and no experimental results tables inside Method.
