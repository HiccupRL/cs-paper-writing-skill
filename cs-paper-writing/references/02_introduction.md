# 02 · Introduction Writing Guide (Logical Rigor & Tension-Driven Narrative)

The Introduction decides whether a reviewer reads the rest of the paper with excitement or skepticism. Every paragraph must lock cleanly into a single deductive chain with **zero logical jumps and zero repetition**.

---

## 1. Quantitative Award-Paper Profile (CVPR / ICCV / NeurIPS)

| Dimension | Award-Paper Range | Practical Rule |
|---|---|---|
| Length | **450–900 words** (median ~610), **5–7 prose paragraphs** | ~1.0–1.5 pages (incl. Fig. 1) |
| Generic background | **≤ 2 sentences** | Reach the specific task and gap by **Paragraph 2** |
| Concrete example | **Paragraph 1 or 2** (65% of award papers) | One vivid failure case, striking number, or scene (not a list of domains) |
| Numbers in Intro | **Median 4** (p90 ≤ 14) | Tell the story; leave tables & ablations to Experiments |
| Closest-work contrast | **~58% through Intro** (right after method) | Mandatory for every CS/CV/RL method paper |
| Logical connectors | **~0.9 per 100 words** (p90 ≤ 1.4) | Let paragraph order and Old→New flow carry logic |
| Sentence length | **Mean 20–24 words** | Put short, quotable sentences (<12 words) at pivots (bottleneck, cause, idea) |

---

## 2. Backward-Then-Forward Logic Architecture

### Think Backward First (Before Writing)
1. What exact technical challenge do we solve, and why is there no established fix?
2. Which specific prior methods naturally lead a reader straight into *this* challenge?
3. What is our core mechanism/insight, and why does it resolve the root cause?
4. What concrete evidence proves it?

### Write Forward (Canonical 5–6 Paragraph Spine)

```text
Para 1 · Setting & Concrete Hook     — Specific task + concrete example/credit (≤2 generic sentences)
Para 2 · Prior Lineage & Tension Gap — Credit SOTA specifically → failure condition + technical ROOT CAUSE
Para 3 · Insight & Proposed Method   — Direct observation + named Idea Handle + Method overview (→ Fig. 1)
Para 4 · Component Coupling / Depth  — How module 2 solves residual issue left by module 1 (no parallel A/B/C list)
Para 5 · Contrast with Closest Work  — Name 1–2 closest papers + checkable technical difference (mechanism/cost/assumption)
Para 6 · Results & Contributions     — Headline quantified gains + concise verifiable contributions (no repetition!)
```

---

## 3. Six Iron Laws of a Rigorous Introduction

### Law 1 — Credit Before Gap (55/55 Award Papers)
Never attack prior work as a strawman. First credit specific prior achievements, and **describe the exact mechanism/component you will later blame** before exposing its failure.
- *Bad*: "Prior RL methods struggle with sample efficiency and stability."
- *Good*: "Model-based methods such as DreamerV3 [X] achieve strong sample efficiency by unrolling latent trajectories over a learned dynamics model. However, because rollouts compound one-step prediction errors exponentially with horizon, value targets degrade sharply under long-horizon sparse rewards."

### Law 2 — Tension Before Idea (Never Patch a Naive Baseline)
Frame the gap as a **structural tension** your idea resolves. Use one of six proven tension archetypes:
1. **Trade-off**: Two desirable properties pull apart (e.g., rendering speed vs. alias-free quality; exploration vs. offline pessimism).
2. **Missing capability**: Existing pipelines fundamentally cannot handle setting X.
3. **Prohibitive obvious fix**: The naive fix works in principle, but is **quantifiably too expensive** (e.g., 100x FLOPs or $O(N^2)$ memory).
4. **Unexplained phenomenon**: An empirical anomaly that contradicts standard theory.
5. **Open question**: A key design/scaling question left unsettled by prior evidence.
6. **Overturned belief**: Controlled experiments refute a common field assumption.

**Forbidden anti-pattern**: Never introduce a contrived "naive baseline" and then add patches A, B, C on top of it—this signals an incremental engineering hack and invites immediate rejection.

### Law 3 — Gap = Failure + Condition + Root Cause
Every gap paragraph must contain all three parts, with the **Root Cause given its own crisp sentence**:
- Failure: *what breaks*
- Condition: *when / under what regime it breaks*
- Root Cause: *"The main reason is that [mechanism A] changes while [mechanism B] remains fixed, causing..."*

### Law 4 — State the Insight Directly & Give It a Handle
- State the insight as an **objective observation about the problem**, not as an announcement formula (`"Our key insight is..."` appears in <8% of award papers; use at most once, ideally zero).
- Give the core idea a memorable **Handle** (distinct from the method acronym) where it is introduced, and reuse that exact term consistently across the paper.
- When explaining 2–3 method components, connect them via **causal dependency** (*"Component A solves X; however, A introduces side effect Y, which Component B eliminates by..."*), **not** three identical parallel sentences (*"A does... B does... C does..."*).

### Law 5 — Mandatory Explicit Contrast with Closest Work
Right after presenting your method (~55–65% through Intro), explicitly name the 1–2 closest competing works and state a **checkable technical difference** (mechanism, assumption, supervision, input/output, or asymptotic/wall-clock cost):
- `"Unlike [X], which requires [costly assumption/step], [Ours] directly [mechanism]..."`
- `"While [X] applies [Y] to [purpose A], we show that..."`

### Law 6 — Say Each Thing Once (Anti-Repetition & Reverse Outlining)
Repetition is the #1 flaw in LLM-assisted introductions.
- **Claim-to-Paragraph Lock**: Assign each item (the gap, the insight, each advantage, each result) to **exactly one paragraph**.
- **One Paragraph = One Message**: Put the paragraph's single message in its **first sentence**.
- **Contributions List (Optional, 2–4 bullets)**: If used, keep each bullet to 1–2 lines, verifiable, and pointing to a section/table (`Sec. 3.2`, `Tab. 1`). Merge sub-modules of one method into a single bullet. **Never** repeat the results paragraph inside the contributions bullets.
- **Reverse Outlining Test**: Extract every paragraph's first sentence in order and read them alone. If the chain has a jump, duplicate beat, or orphan paragraph, rewrite before moving on.

---

## 4. CS / CV / RL Opening Templates (Choose One)

- **V1 (Niche task)**: Define task (`recover [output] from [input]`) → 2–3 concrete applications → prior lineage.
- **V2 (Familiar task)**: Open directly with specific recent milestone/credit → narrow immediately to failure condition.
- **V3 (New setting of familiar task)**: General task importance (1 sentence) → `"This paper focuses on [specific setting]..."` → exact input/output boundary.
- **V4 (Sharp failure hook)**: Credit dominant paradigm in sentence 1–2 → expose sharp failure + root cause right in Paragraph 1 (best for tight 8-page CVPR/ICML papers).

---

## 5. Introduction Checklist

- [ ] Generic field background ≤ 2 sentences; concrete gap appears by Paragraph 2.
- [ ] At least one concrete example (failure scene, striking metric, or analogy) in Paragraph 1–2.
- [ ] Specific prior work credited *before* criticism; the component later blamed is described first.
- [ ] Gap specifies **failure + condition + technical root cause** as a clear tension (zero naive-baseline patching).
- [ ] Insight stated directly as an observation; Idea Handle introduced once and reused consistently.
- [ ] Closest 1–2 works explicitly named with a checkable technical difference.
- [ ] Fig. 1 is referenced in the Intro and visually reinforces the core claim/tension.
- [ ] No limitations, no defensive qualifiers, no implementation details (layers, LR, batch size, GPUs).
- [ ] Reverse outline reads as a tight, non-repeating logical chain; Contributions (if used) do not repeat Results.
- [ ] `check_draft.py` reports 0 `ERROR`s (no em-dashes, no boilerplate, no trailing participial spam).
