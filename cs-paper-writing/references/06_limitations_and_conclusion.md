# 06 · Discussion, Limitations & Conclusion Guide

Close the paper with intellectual honesty, sharp takeaways, and concrete scientific direction—never by copy-pasting the Abstract or ending with vague clichés.

---

## 1. Limitations (Candid, Isolated, Technically Grounded)

### Golden Placement Rule
- **Keep limitations OUT of Abstract, Introduction, and main results topic sentences.**
- Place them once, calmly and concretely, in `\subsection{Limitations}` (end of Experiments) or a dedicated `\section{Limitations and Future Work}` / `\section{Discussion}` (mandatory standalone section at ACL/EMNLP and strongly valued at NeurIPS/ICML/ICLR/CVPR).

### Distinguish Scope Limitations from Preventable Engineering Bugs
- **Prefer Scope & Fundamental Boundary Limitations** (tied to problem assumptions, data/sensor regime, or core approximations):
  - *Good (CV)*: `"Approximating the box filter with an isotropic Gaussian introduces slight over-smoothing at grazing viewing angles (Fig. 7)."`
  - *Good (RL)*: `"Our offline-to-online update assumes deterministic reward feedback and requires an initial dataset with non-zero state-action coverage near optimal trajectories; extending to purely sparse-reward zero-coverage regimes remains open."`
  - *Good (CS/Systems)*: `"Our fused kernel targets contiguous sequence lengths divisible by 64 on Hopper/Ampere GPUs; irregular ragged batches incur padding overhead."`
- **Avoid trivial self-sabotage**: Do not frame limitations around easily fixable coding flaws or missing trivial experiments (which immediately trigger *"Why didn't the authors just run this?"*).
- **Bonus Credibility**: When space permits (especially CV & Robotics/RL), include 1 compact **Failure Case** panel showing *where* and *why* the method breaks.

---

## 2. Broader Impact & Reproducibility Statements (Venue-Dependent)

- **ICML**: Include a concise **Impact Statement** (does not count toward page limit) focusing on concrete dual-use, safety, or deployment considerations rather than generic boilerplate.
- **ICLR / NeurIPS**: Include a brief **Reproducibility Statement** pointing cleanly to exact Appendix sections (hyperparameters, proofs, compute budget, seed settings) and anonymous code/artifact links.

---

## 3. Conclusion (Never Copy-Paste the Abstract)

### Structure (1 Crisp Paragraph, 4–6 Sentences, ~100–160 Words)
1. **Recap Problem & Core Idea (1–2 sentences)**: Synthesize the problem solved and the core principle/Handle from a higher vantage point than the Abstract (using different phrasing).
2. **Distill Strongest Evidence (1–2 sentences)**: Summarize the overarching empirical or theoretical takeaway without mechanically listing every table number again.
3. **Concrete Next Step (1–2 sentences)**: Connect directly to the stated Limitations with a specific, technically actionable future direction—never end with empty filler like *"Exploring more applications is left for future work."*

### Conclusion Template Skeleton
```text
We introduced [Method], a [category] that resolves [core tension] via [Idea Handle / core principle].
By [key mechanism], [Method] [main technical property without repeating every equation].
Across [benchmark scope], [Method] achieves [high-level empirical takeaway] while [efficiency/generalization property].
[One concrete scope boundary] points directly to [specific, actionable next research direction].
```

---

## 4. Checklist

- [ ] Limitations are concrete, tied to fundamental assumptions/approximations/regimes, and stated once in the closing section.
- [ ] Conclusion does NOT copy-paste sentences or full number lists from the Abstract.
- [ ] Conclusion ends with a specific, technically meaningful direction (no generic `"opens new avenues"` or bare `"future work"`).
- [ ] Venue-specific Impact / Ethics / Reproducibility statements included where required.
