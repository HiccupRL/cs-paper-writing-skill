# 03 · Related Work Writing Guide (Concise Subheadings & Taxonomy Positioning)

Related Work is **not** a chronological bibliography dump. Its sole purpose is to establish a clean **technical coordinate system** so reviewers can immediately verify both your domain mastery and your exact novelty boundary.

---

## 1. Subheading Rules (Concise, Explicit, Orthogonal)

- **Count**: **2–4 focused subheadings** (3 is the sweet spot for 8–9 page CS/CV/RL conferences).
- **Formatting**: Use `\paragraph{<Subheading>.}` (compact, ideal for 8-page CVPR/ICML) or `\subsection{<Subheading>}` (for longer NeurIPS/ICLR papers).
- **Conciseness Hard Rule**: Every subheading must be a **2–5 word noun phrase** that instantly reveals the technical taxonomy axis.
  - **Good examples (CV)**:
    - `\paragraph{Feed-Forward 3D Reconstruction.}`
    - `\paragraph{Anti-Aliased Neural Rendering.}`
    - `\paragraph{Camera-Conditioned Video Diffusion.}`
  - **Good examples (RL)**:
    - `\paragraph{Offline Reinforcement Learning.}`
    - `\paragraph{Model-Based Latent Planning.}`
    - `\paragraph{Preference Optimization without Reward Models.}`
  - **Bad examples (Reject & Rewrite)**:
    - `\paragraph{Methods That Try to Improve Sample Efficiency in Complex Environments.}` *(too long, full clause)*
    - `\paragraph{Other Related Approaches.}` *(vague catch-all)*
    - `\paragraph{Recent Deep Learning Methods.}` *(non-discriminative)*
- **Canonical 3-Pillar Split**:
  1. **Pillar 1 — Mainstream methods for the target task** (establishes the baseline landscape).
  2. **Pillar 2 — Methods closest to your core mechanism/idea** (sharpest novelty boundary).
  3. **Pillar 3 — Foundational/auxiliary techniques you build upon** (shows lineage and delta).
- **Orthogonality Check**: Subheadings must carve the literature cleanly without dumping the same papers redundantly across multiple paragraphs.

---

## 2. Anti-"Laundry-List" Writing: The 4-Move Paragraph Template

**Anti-pattern ("报菜名" / Chronological Dump — Strictly Forbidden):**
> *"Smith et al. [1] proposed A using a transformer. Later, Lee et al. [2] introduced B to improve speed. Recently, Wang et al. [3] applied C to 3D scenes..."*

**Required 4-Move Structure (Apply to Every Subheading Block):**

1. **Move 1 · Scope Sentence (1 sentence)**: Define what this line of work targets or its unifying technical paradigm.
2. **Move 2 · Taxonomy Synthesis (2–4 sentences)**: Cluster prior papers by **mechanism, assumption, or optimization paradigm** — cite multiple related papers inside one analytical clause rather than giving each paper its own sentence.
   - *Pattern*: `"Early optimization-based methods [1, 2, 3] fit per-scene parameters via ..., whereas recent feed-forward approaches [4, 5, 6] amortize inference by predicting ..."`
3. **Move 3 · Shared Structural Limitation (1–2 sentences)**: Identify the shared assumption failure, bottleneck, or trade-off that directly connects to your paper's challenge.
4. **Move 4 · Technical Differentiation (1 sentence — Mandatory)**: Close the block by stating how your method differs in **concrete technical terms** (mechanism, supervision, complexity, or assumption) — never marketing adjectives.
   - *Bad*: `"In contrast, our method is more effective and achieves better performance."`
   - *Good*: `"Unlike [4, 5], which require dense multi-view poses at training time, our formulation operates on uncalibrated monocular sequences via joint pose-geometry factorization."`

---

## 3. Placement & Citation Etiquette in CS / CV / RL

### Where Should Related Work Go?
- **Section 2 (Right after Intro)** — Default for **CVPR / ICCV / ECCV / systems / benchmark papers** where readers need the task taxonomy before diving into the pipeline.
- **Section 5 or 6 (After Method or Experiments)** — Often stronger for **ICML / NeurIPS / ICLR theory, RL algorithms, and mechanism papers**, because readers must first see your equations/formulation to appreciate subtle technical distinctions from closely related algorithms.

### Handling Strongest Competitors & Concurrent Work
- **Never hide your strongest competitor**: Reviewers are frequently authors of those exact papers. Cite recent SOTA (last 12–24 months) fairly and accurately.
- **Concurrent arXiv preprints**: Acknowledge genuinely concurrent work (typically within ~2–3 months of submission, per venue policy) respectfully and state the technical distinction calmly.
- **Zero Citation Hallucination**: Every `\cite{}` key must exist in `references.bib` and accurately reflect what the cited paper actually claims and proves. Never cite a paper only because its title sounds relevant.

---

## 4. Related Work Checklist

- [ ] 2–4 subheadings, each a concise **2–5 word** noun phrase with clear orthogonal axes (verified by `check_latex_structure.py`).
- [ ] Zero paper-by-paper chronological laundry lists ("A did X. B did Y. C did Z.").
- [ ] Every subheading block ends with an explicit **technical** (not marketing) distinction from our method.
- [ ] All strongest and most recent competitors (last 1–2 years) are fairly credited and positioned.
- [ ] Every claim about prior work is accurate; every `\cite{}` key resolves in `references.bib` (verified by `check_citations.py`).
