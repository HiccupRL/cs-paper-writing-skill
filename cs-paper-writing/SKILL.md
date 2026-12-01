---
name: cs-paper-writing
description: >-
  Section-by-section academic paper writing, revision, and pre-submission audit
  skill specialized for Computer Science, Computer Vision (CV), and Reinforcement
  Learning (RL) venues (NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV, CoRL, RSS, AAAI,
  ACL). Use when planning a paper story or claim-evidence map, drafting or
  polishing Title, Abstract, Introduction, Related Work, Preliminaries, Method,
  Experiments, Limitations, Conclusion, figures/tables, or running LaTeX,
  citation, style/de-AI, and reviewer-perspective self-audits.
---

# CS / CV / RL Academic Paper Writing Skill

A modular, evidence-first skill for drafting, revising, and auditing publication-ready papers in **Computer Science, Machine Learning, Computer Vision, and Reinforcement Learning**.

## Core Philosophy

1. **Claim-Evidence Engineering, Not Prose Generation.** Every major claim in Title, Abstract, Introduction, and Conclusion must trace to a Method mechanism, theorem, or verified Experiment table/figure.
2. **Progressive Disclosure (Load Only What You Edit).** Never load all reference files at once. Load only the target section reference(s) + global style rules needed for the current task.
3. **Zero Fabrication.** Never invent numbers, baselines, hyperparameters, datasets, equations, or citations. Mark every missing item explicitly with `\TODO{...}` (LaTeX) or `[TODO: ...]` (Markdown) and list it in the author report.
4. **Confident, Direct, Non-Defensive Voice.** Present the strongest wording the evidence supports; isolate limitations to the dedicated Limitations section; eliminate AI clichés and defensive hedge stacking.

---

## Progressive Disclosure Routing Table

Load **only** the files required for the user's current request:

| Task / Section | Reference File(s) to Load | Optional Verification Script |
|---|---|---|
| Story planning, paper type, venue limits, claim map | [00_story_and_venues.md](./references/00_story_and_venues.md) | — |
| Title & Abstract | [01_title_and_abstract.md](./references/01_title_and_abstract.md) + [08_style_deai_antidef.md](./references/08_style_deai_antidef.md) | [check_draft.py](./scripts/check_draft.py) |
| Introduction | [02_introduction.md](./references/02_introduction.md) + [08_style_deai_antidef.md](./references/08_style_deai_antidef.md) | [check_draft.py](./scripts/check_draft.py) |
| Related Work | [03_related_work.md](./references/03_related_work.md) + [08_style_deai_antidef.md](./references/08_style_deai_antidef.md) | [check_latex_structure.py](./scripts/check_latex_structure.py), [check_citations.py](./scripts/check_citations.py) |
| Preliminaries / Problem Formulation & Method | [04_preliminaries_and_method.md](./references/04_preliminaries_and_method.md) | [check_latex_structure.py](./scripts/check_latex_structure.py) |
| Experiments, Ablations & Analysis (incl. RL / CV rigor) | [05_experiments_and_analysis.md](./references/05_experiments_and_analysis.md) | [check_draft.py](./scripts/check_draft.py), [check_latex_structure.py](./scripts/check_latex_structure.py) |
| Discussion, Limitations & Conclusion | [06_limitations_and_conclusion.md](./references/06_limitations_and_conclusion.md) | [check_draft.py](./scripts/check_draft.py) |
| Figures, Tables, Captions & LaTeX Hygiene | [07_figures_tables_latex.md](./references/07_figures_tables_latex.md) | [check_latex_structure.py](./scripts/check_latex_structure.py) |
| Language polishing, De-AI, Anti-Defensive, Paragraph Flow | [08_style_deai_antidef.md](./references/08_style_deai_antidef.md) | [check_draft.py](./scripts/check_draft.py) |
| Pre-submission adversarial review & Rebuttal | [09_review_and_rebuttal.md](./references/09_review_and_rebuttal.md) | All 3 scripts |

---

## Standard End-to-End Workflow

### Phase 1 — Intake & Story Lock (Before Writing Prose)
1. Identify **sub-domain** (`CV` / `RL` / `General ML & CS`), **target venue** (e.g., `CVPR`, `NeurIPS`, `ICML`, `ICLR`, `CoRL`), and **paper type** (Method / Capability / Scaling / Mechanism / Theory / Dataset / Re-examination). Load [00_story_and_venues.md](./references/00_story_and_venues.md).
2. If the user provides an existing draft, **reverse-engineer** its claims, numbers, terminology, and gaps first. Preserve all author-supplied facts, numbers, and symbols verbatim.
3. If critical inputs are missing (core technical gap + root cause, closest competing baseline, key mechanism, or headline numbers), ask once in a compact bulleted list, or proceed using explicit `\TODO{...}` placeholders.
4. Draft a compact **Claim–Evidence Map** (`Claim | Method Section | Experiment/Table/Fig | Status`) before expanding full paragraphs.

### Phase 2 — Section-by-Section Drafting or Revision
1. Load **only** the matching file under `references/` for the section currently being edited.
2. Build a **paragraph-level skeleton** (1 line = 1 paragraph's topic sentence / sole message) before writing full prose.
3. Enforce section-specific invariants:
   - **Intro**: Backward-then-forward logic; credit prior work before gap; gap = failure + condition + root cause; explicit contrast with closest work; each claim stated once.
   - **Related Work**: 2–4 orthogonal, concise subheadings (2–5 words each); group by mechanism/paradigm (zero paper-by-paper laundry list); close each block with a technical distinction.
   - **Method**: Pipeline overview first; each module follows `Need → Mechanism → Property`; explicit delta over base framework; equations followed by intuition; no hyperparameters or results inside Method.
   - **Experiments**: Claim-first paragraphs (`Finding → Table → Margin → Mechanism Reason`); ablations mirror every method claim; enforce RL statistical rigor (*rliable* IQM / bootstrap CI / multi-seed / UTD fairness) and CV protocol/visual rigor (backbone, resolution, zoom-in insets, FPS/FLOPs).
4. After drafting a section, run **Reverse Outlining**: extract every paragraph's first sentence in sequence and verify there are zero logical jumps, orphan paragraphs, or duplicate claims.

### Phase 3 — Style, Anti-Defensive & De-AI Pass
Load [08_style_deai_antidef.md](./references/08_style_deai_antidef.md) and apply:
1. **Anti-defensive pass**: Remove preemptive apologies, negative scope framing, and hedge stacking; keep limitations out of Abstract and Introduction.
2. **Academic De-AI pass**: Strip boilerplate phrases, em-dash pileups, mechanical rule-of-three lists, and trailing participial clauses (`, making ...`, `, enabling ...`) while strictly preserving technical terms, necessary passive voice in Methods, exact numbers, and claim polarity (content lock).

### Phase 4 — Automated Script Verification & Adversarial Self-Review
Run the bundled zero-dependency Python 3 scripts (adjust paths relative to this skill directory):

```bash
python scripts/check_draft.py <tex_or_md_files...> --section <abstract|intro|method|experiments|full>
python scripts/check_latex_structure.py <main_or_section.tex...>
python scripts/check_citations.py <paper_dir_or_tex> --bib <references.bib> [--verify-online]
```

Fix every `ERROR` and review every `WARN` (either fix or document a brief justification). For submission-ready manuscripts, load [09_review_and_rebuttal.md](./references/09_review_and_rebuttal.md) and run a skeptical reviewer audit across five dimensions: contribution, writing clarity, method soundness, experimental rigor, and evaluation/reproducibility completeness.

---

## Non-Negotiable Hard Rules

1. **Zero Hallucination**: Never fabricate numbers, ablations, citations, datasets, theorems, or baselines. Missing data stays `\TODO{...}`.
2. **Claim Strength Calibration**: Abstract, Introduction, Method, Experiments, and Conclusion must assert the exact same claims at the exact same strength. If evidence is missing, weaken the claim or flag `[TODO]`.
3. **One Paragraph, One Message**: State the message in the topic sentence; connect consecutive sentences via Old→New flow (cause, contrast, consequence, refinement).
4. **Terminology & Notation Lock**: Define every symbol and acronym once at first use; keep names and symbols 100% identical across prose, equations, pseudocode, figures, and tables.
5. **No Em-Dashes or Trailing Participial Tails in Core Prose**: Avoid `—` / `---` in Title, Abstract, and Introduction (use colons, commas, parentheses, or a crisp second sentence). Keep sentences ending in `, making / enabling / leading to ...` below 15% (award-paper median is 8%).
6. **Keep Limitations in Their Lane**: Never put limitations, failure disclaimers, or implementation hyperparameters inside the Abstract or Introduction.
7. **LaTeX & Venue Hygiene**: Never hack margins, font sizes, or `\vspace` aggressively to beat page limits; use `booktabs` (zero vertical rules `|`); place table captions **above** tables and figure captions **below** figures; keep `\caption{}` before `\label{}`.

---

## Output Contract

When drafting or revising paper sections, return:
1. **Compact Section Outline** (3–7 lines, one per paragraph role).
2. **Draft / Revised Text** (ready to paste into `.tex` or `.md`, with clean LaTeX macros and explicit `\TODO{...}` for any missing author facts).
3. **Claim–Evidence Map** for major claims touched: `Claim | Evidence Pointer | Status (Supported / Needs Evidence)`.
4. **Verification Summary**: Output highlights from `check_draft.py` / `check_latex_structure.py` / `check_citations.py` (when files are on disk) + unresolved `[TODO]` items and reviewer risks.
