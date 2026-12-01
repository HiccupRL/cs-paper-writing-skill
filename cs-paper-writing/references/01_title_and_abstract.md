# 01 · Title & Abstract Writing Guide

Empirical baselines below are synthesized from sentence-level analysis of 60 CVPR, ICCV, and NeurIPS award papers alongside top CS/ML writing guides.

---

## 1. Title Rules

### Goal
Let a busy area chair or reviewer immediately identify **(a) what problem/domain** and **(b) what core idea/mechanism** the paper brings, while making the paper easy to remember and cite.

### Five Proven Top-Venue Title Patterns
1. **Descriptive (~45%)**: Names the task + mechanism cleanly.
   - *Example pattern*: `Alias-Free Neural Radiance Fields via Integrated Positional Encoding`
2. **`Name: Subtitle` (~42%)**: Memorable method/handle name + concise explanation.
   - *Example pattern*: `VGGT: Visual Geometry Grounded Transformer` / `Mip-Splatting: Alias-free 3D Gaussian Splatting`
3. **Claim / Finding (~7%)**: Best for mechanism discovery, scaling, or re-examination papers.
   - *Example pattern*: `Direct Preference Optimization: Your Language Model is Secretly a Reward Model`
4. **Question (~4%)**: Effective when overturning a widely held assumption.
5. **Metaphor (~2%)**: Use sparingly and only when immediately decoded by the subtitle.

### Title Do's & Don'ts
- **Do** include your **Idea Handle** in the title when you have one (e.g., *Next-Scale Prediction*, *Flow Matching*).
- **Do** keep titles concise (**8–14 words**), rich in exact reviewer-matching keywords (bidding accuracy matters).
- **Don't** start with empty filler: ban `A Novel...`, `An Effective...`, `Towards Better...`, `Improving X with Y and Z`.
- **Don't** stuff unrelated secondary contributions or cryptic acronyms without expansion.

---

## 2. Abstract Rules

### Quantitative Award-Paper Profile (Use as Ranges, Not Mechanical Targets)
- **Length**: **130–220 words** (median 174), **6–9 sentences**, strictly **1 paragraph**.
- **Sentence rhythm**: Mean ~20–25 words; include one short, punchy sentence for the bottleneck or core idea.
- **Numbers**: **1–3 headline numbers** (90% of award papers have ≤ 5 numbers). Save ablations and hyperparams for Experiments.
- **Logical connectors** (`however`, `therefore`, `thus`, `moreover`): **at most 1 per abstract** (median 0.6 / 100 words). Let sentence order carry the logic.
- **Trailing participial tails** (`, making ...`, `, enabling ...`, `, achieving ...`): **0–1 max** (award median 8%; raw LLM drafts hit 40–67%).

### Four Abstract Narrative Arcs

1. **Default Arc — `Setting → Gap → Method → Result → (Release/Stance)`** *(~50% of CS/CV/RL papers)*
   - **S1 (Setting)**: Concrete state of what works today (1 sentence; no "In recent years...").
   - **S2 (Gap + Cause)**: What fails or is missing, under what condition, and *why*.
   - **S3–S4 (Method + Mechanism)**: `We present [Name], a [category] that [core mechanism answering the gap].` Optionally 1 sentence explaining how it works or the underlying observation.
   - **S5–S6 (Evidence)**: 1–2 headline results naming the exact **benchmark and baseline** (e.g., `+3.4 PSNR over 3DGS on Mip-NeRF 360`, `2.3x higher IQM sample efficiency on DMC-Hard`).
   - **S7 (Close)**: Secondary capability, evidence-backed stance, or code/model/dataset release.

2. **Direct Arc — `Method → (Prior Restriction) → Key Design → Result → Release`** *(New capability, systems, datasets)*
   - Open sentence 1 directly with `We present [Name], a [category] that [capability] from [input].`

3. **Insight-Led Arc — `Setting → Gap → Observation → Method → Result`** *(Clear theoretical/mechanistic root cause)*
   - State the observation directly as a plain fact (*"The maximum representable frequency is bounded by the sampling rate of training views."*). **Never** use the formula *"Our key insight is..."* in the abstract.

4. **Study / Theory Arc — `Question/Belief → Study or Formulation → Findings/Theorems → Implication/Stance`** *(Scaling, re-examination, RL/ML theory)*

### Hard Constraints for Abstracts
- **One-to-One Gap–Method Match**: Every bottleneck named in the Gap sentence must be directly answered by the Method sentence.
- **Make Every Adjective Concrete**: Never write "efficient and effective" without an immediate mechanism or number in the same sentence.
- **Include ≥1 Evidenced Evaluative Claim**: Use calibrated strong verbs/comparatives when backed by numbers (`outperforms`, `eliminates`, `20x faster`, `first to ...`).
- **Keep Claim + Number Together**: Do not split a finding from its metric across two choppy sentences.
- **No Limitations, Costs, or Disclaimers**: Never weaken the abstract with caveats or negative scope statements; scope mixed results positively to where the method wins.
- **No Generic Endings**: Ban *"opens new avenues for future research"* or *"paves the way for..."*.
- **No Em-Dashes (`—`, `---`)** and **no citations (`\cite{}`) or undefined acronyms** in the abstract (self-contained for indexing).

### Abstract Checklist
- [ ] One pass tells a reader: task, concrete gap + cause, core mechanism, and quantified evidence.
- [ ] Gap and method match 1-to-1; claims match Introduction strength exactly.
- [ ] Word count 130–220; ≤ 1 logical connector; 0 em-dashes; 0–1 trailing participial tails.
- [ ] No `"In recent years"`, `"novel"`, `"extensive experiments demonstrate the effectiveness"`, or `"Our key insight is"`.
- [ ] Zero limitations/disclaimers; zero unverified or fabricated numbers.
