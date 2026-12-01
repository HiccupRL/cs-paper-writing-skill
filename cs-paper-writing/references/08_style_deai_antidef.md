# 08 · Global Style, Anti-Defensive Writing & Academic De-AI Rules

Apply these rules during drafting and as a dedicated polish pass. Every rule here protects **scholarly rigor and factual fidelity** while stripping weak phrasing and LLM tells.

---

## 1. Paragraph Flow & Clarity (Reverse Outlining)

1. **One Paragraph = One Message**: Every paragraph does exactly one job and announces it in **Sentence 1 (Topic Sentence)**.
2. **Old → New Information Flow**: Start each sentence with familiar context from the previous sentence, and place the new claim/mechanism at the end (stress position).
3. **Explicit Inter-Sentence Relations**: Every consecutive sentence connects via cause, contrast, consequence, refinement, or example—never disconnected lists of facts.
4. **Self-Contained Nouns & Terminology Lock**: Define every acronym and technical term once at first use; never rotate synonyms for a core concept (`"routing module"` / `"gating unit"` / `"selector block"` → pick ONE and lock it).
5. **Kill Nominalizations & Clutter (Stanford *Writing in the Sciences*)**:
   - `perform an evaluation of` → `evaluate`
   - `provide a demonstration of` → `demonstrate`
   - `is able to achieve a reduction in` → `reduces`
   - `it is worth noting that` / `it should be emphasized that` → *(delete completely)*
6. **Reverse Outlining Check**: Extract every paragraph's first sentence in a section. Read them top-to-bottom. Delete, merge, or reorder any paragraph that breaks the deductive spine.

---

## 2. Anti-Defensive Writing (5 Principles)

Adapted from strong research-communication practice to eliminate timid hedging and self-undermining prose:

1. **Press-Release Principle (Not a Lab Log)**: Never narrate the chronological story of failed trials (*"We first tried X, which failed, so we patched it with Y..."*). Organize the paper around the strongest discovery and cleanest conceptual derivation.
2. **Claim-Forward Openings**: Lead abstracts, introductions, and results paragraphs with direct empirical/theoretical claims, not apologetic preambles.
3. **Positive Scope Delimitation**:
   - *Defensive (Ban)*: `"We do not claim that our method solves all offline RL problems, nor is this meant to imply..."`
   - *Constructive (Use)*: `"We evaluate continuous-control offline RL benchmarks spanning sparse and dense reward regimes."`
4. **Calibrated Uncertainty (Zero Hedge Stacking)**:
   - Ban double/triple hedges (`"might potentially suggest"`, `"could possibly indicate"`, `"somewhat tends to improve"`).
   - Anchor uncertainty strictly to concrete bounds (`"within 95% bootstrap CIs"`, `"on 4 of 5 benchmarks"`).
   - Where evidence is clear, assert confidently (`"outperforms"`, `"reduces latency by 3.2x"`, `"first to ..."`).
5. **Structural Isolation of Caveats**: Keep limitations out of Abstract, Introduction, and topic sentences; state them calmly once in Limitations.

---

## 3. Academic De-AI / De-Slop Rules (With Content Lock)

### A. High-Risk AI Cliché Blacklist (Rewrite on Sight)
- **Inflated / theatrical verbs & nouns**: `delve`, `underscore`, `tapestry`, `testament to`, `paradigm shift`, `game-changer`, `beacon`, `landscape` (metaphorical), `pivotal`, `paramount`, `crucial role`, `foster`, `holistic`, `synergy`, `realm`, `intricate`, `meticulous`.
- **Boilerplate academic filler**:
  - `"In recent years, [X] has attracted increasing attention / achieved remarkable success..."`
  - `"Extensive experiments demonstrate the effectiveness and superiority of our proposed method."`
  - `"Our method paves the way for / opens new avenues for future research."`
  - `"Not only does X achieve A, but it also..."` (overused negative-parallelism cadence)
  - `"It is worth noting that..."` / `"Notably, ..."` / `"Crucially, ..."` (at the start of every second sentence)
  - `"Our key insight is..."` (use 0 times in Abstract, at most 1 time in Intro—state the observation directly)

### B. Structural & Rhythmic Guardrails (Calibrated to 60 Award Papers)
- **No Em-Dashes (`—`, `---`) in Title, Abstract, or Introduction**: Rewrite with a colon, comma, parentheses, or a crisp second sentence. (Numeric en-dashes `2--4` and hyphenated compounds `off-policy` are fine.)
- **Suppress Trailing Participial Tails**: Sentences ending in `, making ...`, `, enabling ...`, `, leading to ...`, `, ensuring ...`, `, resulting in ...` appear in only **~8% (p90 ≤ 20%)** of award-paper sentences, vs. **35–67%** in raw LLM drafts. Integrate the cause/mechanism cleanly using `because`, `by`, `while`, `which`, or end the sentence cleanly.
- **Break Mechanical Rule-of-Three**: Do not force every adjective cluster or sentence into three-part parallels (`"faster, simpler, and more scalable"`).
- **Logical Connector Budget**: Keep explicit transition words (`however`, `therefore`, `thus`, `moreover`, `furthermore`, `consequently`) near **~0.9 per 100 words** (≤ 1 in Abstract).
- **Sentence Length Rhythm**: Target mean **20–24 words**; mix full explanatory sentences with short pivot sentences (≤ 12 words) at bottlenecks/causes/core ideas, avoiding both 45-word run-ons and 3+ choppy short sentences in a row.

### C. Protect Genuine Academic Voice & Content Lock (Mandatory During Polish)
When running any De-AI or polishing pass, **NEVER** degrade scholarly precision into casual blog prose:
- **Preserve valid academic conventions**: Appropriate passive voice in Methods/Setup, precise formal definitions, mathematical symbols, citations, and evidence-bound statistical qualifiers.
- **Proposition / Content Lock**: After rewriting any sentence, verify five invariants did **NOT** silently drift:
  1. **Subject & Scope** (which model / subset / benchmark)
  2. **Direction & Polarity** (e.g., *"did not decrease"* must NEVER be strengthened to *"remained constant"* or *"increased"*)
  3. **Exact Numbers & Units** (100% verbatim)
  4. **Causal vs. Correlational Strength** (`correlates with` ≠ `causes`)
  5. **Citation Attribution** (do not attach a citation to a claim that paper did not make)
