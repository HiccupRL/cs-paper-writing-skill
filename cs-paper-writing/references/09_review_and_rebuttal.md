# 09 · Pre-Submission Adversarial Review & Rebuttal Guide (CS / CV / RL)

Use this reference in two modes: **(A) Pre-submission adversarial self-audit** (adopt a skeptical top-venue Area Chair / Reviewer persona to catch rejection risks *before* submission), and **(B) Post-review Rebuttal planning & drafting**.

---

## Part A — Five-Dimension Adversarial Self-Review

Before submitting, audit the full manuscript ruthlessly across five axes and generate a **Prioritized Fix Ledger** (`Critical / Major / Minor`):

### 1. Novelty & Contribution Soundness
- Could a skeptical reviewer dismiss the method as *"just combining A + B"* or *"an incremental patch on a naive baseline"*?
- Are the 1–2 closest recent works (last 12–24 months) explicitly named and technically contrasted in **both** Intro and Related Work?
- Is the claimed contribution accurately scoped—no unscoped *"first"* or *"universal"* claims?

### 2. Logical Clarity & Story Closure
- Do **Title, Abstract, Intro Contributions, Method Subsections, Experiments, and Conclusion** form an airtight 1-to-1 loop with identical claim strength?
- Run reverse outlining on Intro and Method: any logical jump, undefined term, or repeated claim?
- Can a reader understand Fig. 1, Fig. 2, and Table 1 purely from visuals + captions?

### 3. Method & Theoretical Rigor
- Is the **Delta** over the base algorithm/model unmistakably clear?
- Are all equations dimensionally/mathematically consistent, with every symbol defined once?
- **Theory**: Are Assumptions stated explicitly and realistically? Do Appendix proofs actually match main-text Theorem statements (same constants, assumptions, notation)?
- **RL**: Is the MDP/POMDP regime unambiguous and is there an explicit Algorithm box?

### 4. Experimental Strength & Fairness (CS / CV / RL Fatal Rejection Triggers)
- **Missing Strong Baseline**: Did you omit an obvious recent SOTA baseline?
- **Unfair Comparison**: Different backbone, extra pretraining data, higher resolution, or higher RL UTD ratio / compute budget without controlled parity?
- **RL Statistical Weakness**: Fewer than 5 seeds without justification? Missing *rliable* IQM / 95% bootstrap CIs / error bars? Ambiguous x-axis (env steps vs. gradient steps)? Undisclosed per-task hyperparameter tuning?
- **CV Weakness**: Missing perceptual or efficiency metrics (`LPIPS/FID` + `FPS/VRAM/FLOPs`)? Unfair/cherry-picked qualitative comparisons without zoom-ins?
- **Ablation Gaps**: Is any proposed component or loss term unablated? Does any ablation actually show a module hurts or adds negligible gain?

### 5. Integrity, Citations & Venue Compliance
- Run all three verification scripts: `check_draft.py`, `check_latex_structure.py`, `check_citations.py --verify-online`.
- Zero `\TODO{}` / `[TODO]` / `??` / undefined references / overfull hboxes.
- Numbers in Abstract, Intro, Results prose, and Tables match **to the last decimal digit** (check bolding accuracy too!).
- Venue-specific compliance verified: exact page limit, anonymity (no author/lab/repo leaks in double-blind PDF/metadata/supplementary!), NeurIPS Checklist / ICML Impact Statement / ACL Limitations.

---

## Part B — Rebuttal Triage & Author Response Strategy

Remember the **Two-Audience Rule**: You are writing both to persuade the **Reviewers** *and* to give the **Area Chair (AC)** crisp, verifiable ammunition to justify acceptance.

### Step 1 · Concern Triage Matrix
Parse every review into atomic concerns and classify each into one of four buckets:
1. **Fatal / Score-Moving (Must Fix + Run Experiment)**: Missing strong baseline, key ablation, statistical rigor (extra RL seeds / CIs), fairness/compute comparison, or major technical misunderstanding.
2. **Clarification / Already in Paper**: Reviewer missed an existing detail → answer politely with exact pointer (`Sec. 3.2, L214`, `Tab. 2`, `App. B`) and summarize the answer inline so they don't have to hunt.
3. **Valid Scope Limitation / Minor Fix**: Acknowledge constructively without groveling; state the exact revision added to the manuscript/Limitations.
4. **Out-of-Scope / Unreasonable Request**: Politely bound scope with concrete technical reasoning (never argue emotionally or accuse the reviewer of not reading).

### Step 2 · Prioritizing Rebuttal Experiments (Time-Budgeted)
- Rank requested experiments by **(a) how many reviewers asked for it**, **(b) whether it removes a reject reason**, and **(c) GPU-hour feasibility before deadline**.
- Share common new baselines/ablations in a **Global Author Response (if supported by venue)** and cross-reference from individual reviewer replies to stay under character limits.

### Step 3 · Response Drafting Rules
- **Lead with the Direct Answer & Result**: Never bury a new experiment result beneath three lines of polite filler.
  - *Good*: `We added [Baseline X] under identical 1M-step and wall-clock budgets (5 seeds); Ours outperforms X by +6.4% IQM (Table R1).`
  - *Bad*: `We sincerely thank the reviewer for this very insightful and constructive suggestion. We completely agree that comparing with X is important...`
- **Compact Mini-Tables**: Format new quantitative results cleanly in Markdown/plain-text aligned tables (`Table R1`, `Table R2`).
- **Quote-and-Anchor**: Label each concern (`W1`, `Q1`) with a 5–10 word bold summary so the AC can scan the entire thread in 30 seconds.
- **Zero Fabrication / Zero Overpromising**: Never promise camera-ready experiments you haven't verified can actually succeed; every number in the rebuttal must trace to a real log.
- **Tone Check**: Respectful, objective, confident, concise—zero defensiveness, zero sycophancy (`"We deeply appreciate your extraordinarily insightful review..."`).
- **Venue AI Policy Check**: Always check the conference's current policy on LLM usage during the rebuttal period before drafting or submitting.
