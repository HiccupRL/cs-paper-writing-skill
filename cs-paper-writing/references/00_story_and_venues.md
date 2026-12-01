# 00 · Story Planning, Paper Routing & CS/CV/RL Venue Profiles

Use this reference **before drafting prose** to lock the narrative spine, paper type, claim-evidence contract, and target venue constraints.

---

## 1. Backward-First Story Planning

Never start by writing "In recent years, deep learning has..." Answer these five questions in 1–2 sentences each before outlining:

1. **Concrete Technical Problem**: What exact task/setting are we solving, and under what condition do current SOTA methods break or become prohibitive?
2. **Root Cause (Not Symptom)**: *Why* do prior methods fail at the mechanism, assumption, or complexity level?
3. **Core Insight & Idea Handle**: What single observation or principle resolves this tension? Give the core idea a short reusable phrase (**Idea Handle**, distinct from the method acronym, e.g., *"next-scale prediction"*, *"direct preference optimization"*, *"frequency-aware 3D filtering"*).
4. **Claim Calibration**: Complete this sentence:
   > *We show that [Method/Finding] achieves [quantified outcome] on [scope/benchmarks] because [core mechanism].*
5. **Closest Competitor**: Which 1–2 recent papers are closest to ours, and what is the **single sharpest checkable difference** (mechanism, assumption, supervision, compute/sample complexity, or capability)?

---

## 2. Routing by CS / CV / RL Paper Type

Select the paper archetype first; it determines the Abstract arc, Intro flow, Fig. 1 design, and Experiment priorities:

| Type | Examples in CS / CV / RL | Abstract & Intro Narrative Arc | Primary Fig. 1 Type |
|---|---|---|---|
| **T1 · Method Improvement** | Better 3DGS, faster Diffusion, stronger Offline RL / Actor-Critic | Credit SOTA → Failure condition + Root cause → Mechanism → Quantified gain over SOTA | Contrast (prior failure vs. ours) or Showcase |
| **T2 · New Capability / Task** | Zero-shot 4D generation, new embodied manipulation setting | Concrete scenario → Why existing pipelines cannot do it → Core enabling design → Demonstrations + new protocol | Visual Showcase or Concept |
| **T3 · Empirical Scaling / Recipe** | Scaling laws for RL / VLMs / world models, training recipes | Practical bottleneck → Open question → Controlled study design → Discovered regularity → Actionable recipe | Quantitative Scaling / Pareto Plot |
| **T4 · Re-examination / Diagnosis** | Auditing benchmarks, exposing flaws in standard RL/CV baselines | Common belief credited fairly → Question why evidence is inconclusive → Controlled test → Findings → Field stance | Diagnostic Plot / Failure Breakdown |
| **T5 · Mechanism / Interpretability** | Explaining grokking, representation collapse, exploration dynamics | Puzzling phenomenon → Why prior explanations fail → Named mechanism thesis → Controlled + tractable evidence | Conceptual Mechanism Diagram + Plot |
| **T6 · Theory / Algorithms** | Regret bounds, sample complexity, convergence guarantees | Open theoretical question → Known bounds & gaps → Main theorem in plain words + proof technique → Tightness & implications | Conceptual / Bounds Comparison Table |
| **T7 · Dataset / Benchmark / Sim** | New RL benchmark, 3D/embodied dataset, evaluation suite | Missing capability in existing data → Why naive collection fails → Collection principle + scale → Baseline findings + release | Resource Overview / Taxonomy Grid |
| **T8 · Systems / Efficiency** | Kernel/compiler speedup, memory-efficient training, real-time inference | Latency/memory bottleneck quantified → Why obvious fix degrades quality/cost → System-algorithm co-design → Speedup + quality parity | Latency–Quality Pareto Curve + System Diagram |

---

## 3. Claim–Evidence Matrix (Mandatory Before Full Draft)

Maintain this table across the entire paper lifecycle:

```markdown
| ID | Claim (Exact Strength) | Method Section | Experiment / Proof | Status |
|---|---|---|---|---|
| C1 | Eliminates aliasing across unseen zoom scales | Sec. 3.2 (3D Filter) | Tab. 1 (multi-scale PSNR/LPIPS), Fig. 4 | Supported |
| C2 | Improves sample efficiency by 2.4x at equal UTD | Sec. 3.3 (Latent Critic) | Fig. 5 (IQM curves), Tab. 3 (wall-clock) | Needs Evidence [TODO] |
```

**Enforcement Rules:**
- Every claim in Abstract and Introduction must have a row in this table.
- Every row with `Needs Evidence` must either get a `\TODO{}` experiment plan or have its wording scoped/weakened in Abstract & Introduction before submission.
- Any experiment that maps to **no** claim belongs in the Appendix.

---

## 4. Target Venue Profiles (CS / CV / RL)

Always verify the exact year's official Call for Papers (CfP), as page limits and mandatory sections occasionally shift.

| Venue | Format & Typical Main Body Limit | Page-1 / Layout Norms | Mandatory & High-Priority Review Expectations |
|---|---|---|---|
| **CVPR / ICCV / ECCV** | 2-column, **8 pages** (excl. refs) | Page-1 full-width visual Teaser (Fig. 1) strongly expected; `\cref` standard; supplementary PDF + video/HTML common | Crisp visual comparisons with zoomed-in insets; fair backbone/resolution parity; thorough ablations; FPS/FLOPs/VRAM table; limitations before conclusion |
| **NeurIPS** | 1-column, **9 pages** (excl. refs & checklist) | Fig. 1 on Page 1–2 (plot or concept); **Mandatory Paper Checklist** after references | Strict reproducibility & statistical rigor (error bars / CIs / seeds / compute disclosure); Broader Impact / Limitations explicitly addressed; clear theory assumptions |
| **ICML** | 2-column, **8 pages** (excl. refs & impact statement) | Clean 2-col math & plots; **Impact Statement** section required (does not count toward page limit) | Mathematical precision; theoretical-empirical alignment; RL papers scrutinized heavily for *rliable* stats & UTD/compute fairness; clean algorithm boxes |
| **ICLR** | 1-column, **9–10 pages** (check CfP; excl. refs) | OpenReview public discussion; Ethics & **Reproducibility Statement** encouraged (outside page limit) | High bar for clarity, ablations, negative/failure analysis, and scientific insight over incremental engineering; clean anonymous code link |
| **CoRL / RSS** | 8 pages (2-col RSS / 1-col CoRL) | Real-robot / sim-to-real visual Fig. 1 | Physical hardware setup details, real-world trial counts (e.g., 20 rollouts per task), explicit failure mode breakdown & safety/reset protocols |
| **AAAI / ACL / EMNLP** | 2-column, 7–8 pages (ACL has dedicated Limitations page) | Compact intro + tight tables | ACL/EMNLP require mandatory **Limitations** section (non-penalized extra page) and Ethical Considerations; statistical significance testing |

---

## 5. Sub-Domain Sanity Checklist (CS / CV / RL)

- **If RL**: Did you lock MDP notation, online/offline/off-policy boundary, multi-seed statistical metric (IQM + 95% bootstrap CI via *rliable*), env-step vs. wall-clock compute parity, and algorithm pseudocode?
- **If CV**: Did you lock Page-1 Teaser design, backbone/pretraining/resolution fairness, quantitative + zoomed qualitative evidence, and inference speed/memory footprint?
- **If CS Theory / Systems**: Did you lock exact Assumptions (and verify they are realistic), Big-O complexity + wall-clock hardware profiling, and clear Theorem-to-Appendix proof links?
