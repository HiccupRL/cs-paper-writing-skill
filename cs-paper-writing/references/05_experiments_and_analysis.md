# 05 · Experiments & Analysis Writing Guide (CS / CV / RL)

Experiments are where CS, CV, and RL papers are won or lost. Reviewers read this section adversarially—every baseline, statistical protocol, ablation, and compute budget must hold up under scrutiny.

---

## 1. Evidence Map First (Hard Gate)

Before drafting prose, verify the 1-to-1 map from `00_story_and_venues.md`:
- Every claim in Abstract / Intro / Method → has at least one table, curve, or figure proving it.
- Every table/figure in the main paper → proves at least one stated claim (move orphan experiments to Appendix).
- Missing numbers stay `\TODO{}`—**never** extrapolate or fill in plausible placeholder numbers.

---

## 2. The Six Experiment Moves (E0–E5)

### E0 · Opener (Roadmap or Research Questions)
Open with 1–3 sentences stating what is evaluated and in what order, or frame the section around 3–4 concrete research questions:
- **RQ1 (Effectiveness)**: Does our method outperform strong, recent SOTA baselines on standard benchmarks?
- **RQ2 (Causality / Ablations)**: Does each proposed component measurably contribute to the gain?
- **RQ3 (Efficiency / Scaling / Generalization)**: How does it behave under OOD regimes, larger scale, or strict compute/latency budgets?

### E1 · Setup (Fairness Stated Once, Transparently)
Use crisp run-in headings (`\paragraph{Benchmarks & Datasets.}`, `\paragraph{Baselines.}`, `\paragraph{Metrics.}`, `\paragraph{Implementation & Compute.}`):
- **Benchmarks**: State dataset/suite versions, splits, task counts, and why they cover the target challenge (typically ≥ 3 standard benchmarks or a recognized multi-task suite).
- **Baselines**: Include **recent strong SOTA (last 12–24 months)** and note how each was run (official repo, identical data split, author-reported vs. reproduced). **Never omit the most obvious strong competitor.**
- **Metrics**: Always label direction (`↑` higher is better / `↓` lower is better) and units (`ms`, `GB`, `FPS`).
- **State fairness ONCE**: Declare identical data splits, backbone, compute budget, or official codebases here—do **not** repeat defensive fairness caveats in every subsequent results sentence.

### E2 · Main Results: `Claim → Table → Margin → Mechanism Reason → Qualitative Fig`
Never open results paragraphs with a passive *"Table 1 shows the results on X."* Always lead with the finding:
1. **Claim First**: State the headline finding and cite the table (`Our method outperforms all baselines across four benchmarks (Tab. 1)...`).
2. **Quantify the Margin**: Report the exact improvement over the strongest baseline (keep **≤ 2–3 numbers per sentence**; leave the full grid in the table).
3. **Explain WHY via Mechanism**: Tie the gain directly back to your Method (`...because the 3D smoothing filter bounds maximum Gaussian frequency under zoom-out`).
4. **Qualitative / Diagnostic Pointer**: Point to the matching visual or curve (`Fig. 4`).
5. **Honesty on Trade-offs**: If a metric ties or slightly trails a specialist baseline, do not hide it—explain the trade-off calmly (e.g., 4x faster inference with 0.1 dB difference).

### E3 · Ablation Studies (Mirror Every Method Claim)
- Include **one explicit ablation variant per proposed module or loss term**, named transparently by the change (`w/o Prior Preservation`, `w/o Spectral Filter`, `Single-Q vs. Clipped Double-Q`).
- Frame ablations around specific causal questions (*"Does component A alone account for the OOD gain, or is interaction with B required?"*).
- Pair key ablations with a qualitative figure or learning curve when visual/dynamic behavior clarifies the delta.

### E4 · In-Depth Analysis, Efficiency & Stress Tests
- Compute/runtime table (**Wall-clock time, GPU hours, FPS, FLOPs, VRAM, parameter count**).
- Hyperparameter sensitivity (show a flat/stable plateau rather than a razor-thin magic value).
- Scaling behavior, OOD / noisy / adversarial stress tests, and error/failure breakdown.

### E5 · Limitations
Either as the final subsection of Experiments (`\subsection{Limitations}`) or its own short section before Conclusion (see `06_limitations_and_conclusion.md`).

---

## 3. Domain-Specific Rigor Checklists (RL vs. CV vs. General CS)

### A. Reinforcement Learning (RL) Rigor — *Top-Venue Non-Negotiables*
1. **Statistical Protocol (*rliable*, Agarwal et al., NeurIPS 2021)**:
   - Never rely solely on mean ± std over 3 seeds on high-variance suites (Atari, DMC, Meta-World, MuJoCo, Craftax, OGBench).
   - For multi-task aggregation, report **Interquartile Mean (IQM)** with **95% Stratified Bootstrap Confidence Intervals** (plus Optimality Gap, Performance Profiles, or Probability of Improvement where appropriate).
   - Explicitly state: **number of training seeds** (recommend ≥ 5–10 for standard RL; justify if ≥ 3 for heavy LLM/VLA RL), **evaluation rollouts per checkpoint**, and whether training/evaluation seeds are disjoint.
2. **Sample Efficiency vs. Compute / UTD Parity**:
   - Clearly label curve x-axes: **Environment Steps**, **Frames**, **Gradient Steps**, or **Wall-Clock Time**.
   - If your method raises the **UTD (Update-to-Data) ratio**, adds ensemble critics, or trains a world model, you **must** also compare **wall-clock training time / GPU-hours** against baselines—claiming "2x sample efficiency" using 10x compute without disclosure is an instant reject at ICML/NeurIPS/ICLR.
3. **Environment & Tuning Transparency**:
   - Report action repeat, frame stack, sticky actions, episode horizon, early termination, and any reward scaling/clipping.
   - For **Offline RL / RLHF / RLVR**: explicitly disclose whether hyperparameters are **shared globally across tasks** or **tuned per task**, and how checkpoint selection (online validation rollouts vs. offline OPE vs. last checkpoint) was performed.
4. **Sim-to-Real / Embodied RL (CoRL / RSS)**:
   - Report physical hardware specs, real-world trial counts (e.g., 20 trials per task across randomized initial poses), reset protocol, and structured failure categorization.

### B. Computer Vision (CV) Rigor — *Top-Venue Non-Negotiables*
1. **Protocol & Backbone Parity**:
   - Explicitly state backbone architecture (`ViT-L/14`, `SDXL`, `3DGS`), pretraining weights/data, input/output resolution, training iterations/epochs, and inference settings (denoising steps, CFG scale, TTA).
   - Never compare your method with stronger pretraining or extra data against a baseline trained from scratch without clearly marking the data/backbone column in the table.
2. **Balanced Metrics + Efficiency**:
   - Report complementary metrics: e.g., **PSNR / SSIM (pixel fidelity) + LPIPS / FID (perceptual/distribution)**, **mAP / mIoU**, **Chamfer / F-Score**, **VBench / CLIP / VLM-judge** (specify exact evaluation library/model version).
   - Always include an efficiency comparison: **Inference latency (ms) / FPS, peak VRAM (GB), Parameters (M), and FLOPs (G)** on a named GPU (`RTX 4090` / `A100-80G` / `H100`, specifying FP16/BF16/FP32).
3. **Qualitative Comparison Integrity**:
   - Show side-by-side comparisons on **identical inputs/views/prompts** with **consistent column/row ordering** (put `Ours` and `GT` consistently on the right or bottom).
   - Use **zoomed-in red/green insets** or error maps to make subtle artifacts (aliasing, blur, ghosting, temporal flicker) immediately visible at print scale.
   - Avoid pure cherry-picking: include diverse/challenging scenes and refer to uncurated grids or videos in Supplementary Material.

### C. General CS / Systems / Theory Rigor
- **Hardware & Environment**: Exact GPU/CPU model, CUDA/PyTorch/JAX version, precision (`bf16`/`fp16`/`fp8`), batch size, and total GPU-hours.
- **Empirical Verification of Theory**: For theoretical papers, include synthetic or controlled experiments directly testing whether the derived scaling/convergence rates and key assumptions hold empirically.

---

## 4. Tense & Style Rules for Experiments
- **Past tense** for actions performed during your study (`"We trained all models for 1M steps..."`, `"We evaluated..."`).
- **Present tense** for what results demonstrate (`"Ours outperforms X by +4.2%..."`, `"Figure 4 shows that..."`).

---

## 5. Experiments Checklist

- [ ] Every Intro/Method claim has an explicit table/figure; no missing numbers fabricated (`\TODO{}` used).
- [ ] Setup specifies datasets, metrics (`↑`/`↓`), strong recent baselines, compute/hardware, and fair protocol once.
- [ ] Every results paragraph opens with the finding (claim-first), states margin, and ties gain to the mechanism.
- [ ] Ablations cover every core component/loss term with transparent variant names (`w/o ...`).
- [ ] **RL**: Multi-seed count disclosed; IQM + 95% bootstrap CI / error bars shown; x-axis & UTD/wall-clock parity clear.
- [ ] **CV**: Backbone/resolution/pretraining parity clear; zoomed qualitative comparisons + FPS/VRAM/FLOPs reported.
- [ ] Trade-offs and negative/failure cases handled honestly without weakening main claims.
