# CS / CV / RL Academic Paper Writing Skill (`cs-paper-writing`)

A modular, evidence-first Agent Skill tailored specifically for **Computer Science, Computer Vision (CV), and Reinforcement Learning (RL)** venues (**NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV, CoRL, RSS, AAAI, ACL**).

Compatible with **Antigravity**, **Claude Code**, **Codex**, **Cursor**, and **Gemini CLI** via the open `SKILL.md` standard.

---

## Why This Skill?

1. **100% Focused on CS / CV / RL**: Strips out generic humanities/bio/IMRaD noise and encodes exact top-venue conventions:
   - **RL Rigor**: MDP/POMDP regime clarity, *rliable* IQM + 95% stratified bootstrap CIs, multi-seed & rollout disclosure, UTD/wall-clock compute parity, and `algorithm2e` pseudocode.
   - **CV Rigor**: Page-1 full-width Teaser strategy, zoomed-in qualitative comparisons, backbone/resolution/pretraining parity, and FPS/FLOPs/VRAM profiling.
   - **CS Theory & Systems Rigor**: Explicit Assumptions & non-vacuous Theorems, Big-O complexity + hardware wall-clock profiling, and venue checklists.
2. **Progressive Disclosure (Section-by-Section)**: `SKILL.md` stays lean and loads only the exact reference needed for the section being edited (`00` through `09`).
3. **Mechanical Verification Scripts (Zero Dependencies)**: Ships three Python 3 stdlib scripts (`check_draft.py`, `check_latex_structure.py`, `check_citations.py`) that enforce De-AI thresholds, Related Work subheading conciseness, `booktabs` tables, cross-reference integrity, and online citation verification via Crossref/arXiv.

---

## Layout

```text
cs-paper-writing-skill/
├── README.md
├── install.ps1                          # Windows installer (Antigravity / Codex / Claude Code)
├── install.sh                           # macOS / Linux installer
└── cs-paper-writing/                    # Portable Agent Skill package
    ├── SKILL.md                         # Canonical entrypoint & progressive disclosure router
    ├── references/
    │   ├── 00_story_and_venues.md       # Backward planning, 8 paper types, Claim-Evidence map, venues
    │   ├── 01_title_and_abstract.md     # 5 title patterns, Idea Handle, 130-220w abstract arcs
    │   ├── 02_introduction.md           # 6 logical iron laws, 6 tension types, Closest-Work contrast
    │   ├── 03_related_work.md           # 2-5 word orthogonal subheadings, 4-move anti-laundry-list
    │   ├── 04_preliminaries_and_method.md # MDP/notation, Pipeline-first, M1-M5, Need->Mechanism->Property
    │   ├── 05_experiments_and_analysis.md # E0-E5, Claim-first results, RL (rliable/UTD) & CV rigor
    │   ├── 06_limitations_and_conclusion.md # Isolated scope limitations & non-repetitive conclusion
    │   ├── 07_figures_tables_latex.md   # Fig. 1 selection, bold takeaway captions, booktabs tables
    │   ├── 08_style_deai_antidef.md     # Old->New flow, Anti-defensive 5 rules, De-AI + Content Lock
    │   └── 09_review_and_rebuttal.md    # 5-dimension adversarial self-review & Rebuttal triage
    └── scripts/
        ├── check_draft.py               # Prose/De-AI/anti-defensive/TODO/sentence-rhythm auditor
        ├── check_latex_structure.py     # Related Work subheadings, booktabs, figures, refs auditor
        └── check_citations.py           # BibTeX consistency + optional Crossref/arXiv verification
```

---

## Installation

```bash
git clone https://github.com/HiccupRL/cs-paper-writing-skill.git
cd cs-paper-writing-skill
```

### Windows (PowerShell)
```powershell
# Install for Antigravity / Codex (~/.agents/skills/cs-paper-writing)
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target agents

# Install for Claude Code (~/.claude/skills/cs-paper-writing)
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target claude

# Install for both
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target all
```

### macOS / Linux
```bash
chmod +x install.sh
./install.sh agents   # ~/.agents/skills/cs-paper-writing
./install.sh claude   # ~/.claude/skills/cs-paper-writing
./install.sh all      # both
```

---

## Usage Examples

- **Drafting a section**:
  > *"Use `cs-paper-writing` to revise `sec/1_intro.tex` for ICML. Enforce backward-forward tension logic, add an explicit closest-work contrast, and run `check_draft.py` afterward."*
- **Tightening Related Work**:
  > *"Use `cs-paper-writing` to reorganize `sec/2_related.tex` into 3 concise 2–5 word subheadings, eliminate paper-by-paper laundry lists, and verify with `check_latex_structure.py`."*
- **Pre-submission audit**:
  > *"Run `cs-paper-writing` pre-submission audit on `paper/main.tex` and `paper/references.bib` (including RL statistical rigor and online citation verification)."*

## Running Scripts Standalone

```bash
python cs-paper-writing/scripts/check_draft.py paper/sec/0_abstract.tex paper/sec/1_intro.tex
python cs-paper-writing/scripts/check_latex_structure.py paper/main.tex
python cs-paper-writing/scripts/check_citations.py paper/ --bib paper/references.bib --verify-online
```
