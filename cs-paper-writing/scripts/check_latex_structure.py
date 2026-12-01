#!/usr/bin/env python3
"""
check_latex_structure.py — Structural & LaTeX hygiene auditor for CS/CV/RL papers.

Checks:
  1. Related Work subheading conciseness (2-5 words, 2-4 pillars, no vague catch-alls,
     no consecutive 'Author et al.' laundry-list paragraphs).
  2. Table hygiene (booktabs, zero vertical lines '|', caption ABOVE tabular, label AFTER caption,
     metric direction arrows).
  3. Figure hygiene (caption BELOW graphics, label AFTER caption, bold takeaway caption opener,
     raster plot detection).
  4. Cross-reference integrity (undefined \ref/\cref, unreferenced fig/tab labels).
  5. Layout hygiene (aggressive negative \vspace, non-breaking tie before \cite).

Zero external dependencies (Python 3 stdlib only).
"""

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

VAGUE_SUBHEADINGS = {
    "other methods", "other approaches", "other works", "other related work",
    "other related methods", "miscellaneous", "general methods", "recent methods",
    "recent works", "previous methods", "existing methods", "traditional methods",
}


def strip_comments(text: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", ln) for ln in text.splitlines())


def resolve_tex_files(inputs: List[str]) -> List[Path]:
    paths: List[Path] = []
    seen: Set[Path] = set()

    def add_path(p: Path) -> None:
        rp = p.resolve()
        if rp in seen or not rp.exists():
            return
        seen.add(rp)
        paths.append(rp)
        txt = strip_comments(rp.read_text(encoding="utf-8", errors="replace"))
        for m in re.finditer(r"\\(?:input|include)\{([^}]+)\}", txt):
            rel = m.group(1).strip()
            cand = rp.parent / (rel if rel.endswith(".tex") else rel + ".tex")
            if cand.exists():
                add_path(cand)

    for item in inputs:
        p = Path(item)
        if p.is_dir():
            for tf in sorted(p.rglob("*.tex")):
                add_path(tf)
        else:
            add_path(p)
    return paths


def clean_title_words(title: str) -> List[str]:
    t = re.sub(r"\\[a-zA-Z]+\*?\{([^}]*)\}", r"\1", title)
    t = re.sub(r"\\[a-zA-Z]+", " ", t)
    t = re.sub(r"[^A-Za-z0-9\-\s]", " ", t)
    return [w for w in t.split() if w]


def check_related_work(full_text: str, errors: List[str], warns: List[str], notes: List[str]) -> None:
    sec_re = re.compile(r"\\section\*?\{([^}]*)\}", re.IGNORECASE)
    matches = list(sec_re.finditer(full_text))
    for i, m in enumerate(matches):
        sec_title = m.group(1).strip().lower()
        if "related work" not in sec_title and "prior work" not in sec_title:
            continue
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(full_text)
        body = full_text[start:end]

        subs = re.findall(r"\\(?:subsection|paragraph)\*?\{([^}]+)\}", body)
        if len(subs) == 0:
            warns.append("Related Work: No \\subsection or \\paragraph subheadings found (recommend 2-4 concise thematic pillars).")
        elif len(subs) > 5:
            warns.append(f"Related Work: {len(subs)} subheadings found; consolidate into 2-4 orthogonal pillars.")
        else:
            notes.append(f"Related Work: {len(subs)} subheadings found: {subs}")

        for sub in subs:
            words = clean_title_words(sub)
            norm = " ".join(w.lower() for w in words)
            if len(words) > 6:
                warns.append(f"Related Work subheading too verbose ({len(words)} words; aim for 2-5): `{sub}`")
            if norm in VAGUE_SUBHEADINGS:
                warns.append(f"Related Work subheading too vague: `{sub}` — name the concrete technical axis.")

        # Detect consecutive 'Author et al.' / '\citet{}' laundry-list sentences
        body_prose = re.sub(r"\\(?:subsection|subsubsection|paragraph)\*?\{[^}]*\}", "\n", body)
        body_prose = re.sub(r"\bet\s+al\.", "et al<DOT>", body_prose)
        sents = re.split(r"(?<=[.!?])\s+|\n+", body_prose)
        laundry_run = 0
        max_run = 0
        for s in sents:
            s_strip = s.replace("<DOT>", ".").strip()
            if not s_strip:
                continue
            if re.match(r"^([A-Z][a-z]+\s+et\s+al\.|\\citet\{)", s_strip):
                laundry_run += 1
                max_run = max(max_run, laundry_run)
            else:
                laundry_run = 0
        if max_run >= 3:
            warns.append(
                f"Related Work: {max_run} consecutive sentences open with 'Author et al.' / \\citet{{}} "
                "(laundry-list / '报菜名' pattern); cluster papers by mechanism instead."
            )


def check_tables(text: str, fname: str, errors: List[str], warns: List[str], notes: List[str]) -> None:
    for idx, m in enumerate(re.finditer(r"\\begin\{table\*?\}(.*?)\\end\{table\*?\}", text, re.S), start=1):
        blk = m.group(1)
        # Vertical rules in tabular spec
        for tm in re.finditer(r"\\begin\{tabular\*?\}(?:\[[^\]]*\])?(?:\{[^}]*\})?\{([^}]+)\}", blk):
            spec = tm.group(1)
            if "|" in spec:
                errors.append(f"{fname} Table #{idx}: Vertical rule '|' in tabular spec `{spec}` (violates booktabs style).")
        # hline usage
        if re.search(r"\\hline\s*\\hline", blk):
            errors.append(f"{fname} Table #{idx}: Double \\hline detected; use booktabs (\\toprule/\\midrule/\\bottomrule).")
        elif "\\hline" in blk and "\\toprule" not in blk:
            warns.append(f"{fname} Table #{idx}: Uses \\hline instead of booktabs (\\toprule/\\midrule/\\bottomrule).")

        # Caption vs tabular order
        cap_m = re.search(r"\\caption(?:\[[^\]]*\])?\{", blk)
        tab_m = re.search(r"\\begin\{tabular", blk)
        lbl_m = re.search(r"\\label\{([^}]+)\}", blk)
        if cap_m and tab_m and cap_m.start() > tab_m.start():
            errors.append(f"{fname} Table #{idx}: \\caption appears AFTER \\begin{{tabular}}; table captions MUST go above.")
        if cap_m and lbl_m and lbl_m.start() < cap_m.start():
            errors.append(f"{fname} Table #{idx}: \\label{{{lbl_m.group(1)}}} appears BEFORE \\caption (causes wrong table numbers).")

        # Direction arrows
        if not re.search(r"(\\uparrow|\\downarrow|↑|↓)", blk):
            notes.append(f"{fname} Table #{idx}: No metric direction arrows (\\uparrow/\\downarrow) found; add if reporting metrics.")


def check_figures(text: str, fname: str, errors: List[str], warns: List[str], notes: List[str]) -> None:
    for idx, m in enumerate(re.finditer(r"\\begin\{figure\*?\}(.*?)\\end\{figure\*?\}", text, re.S), start=1):
        blk = m.group(1)
        cap_m = re.search(r"\\caption(?:\[[^\]]*\])?\{(.*)", blk, re.S)
        inc_m = re.search(r"(\\includegraphics|\\begin\{tikzpicture\})", blk)
        lbl_m = re.search(r"\\label\{([^}]+)\}", blk)

        if cap_m and inc_m and cap_m.start() < inc_m.start():
            warns.append(f"{fname} Figure #{idx}: \\caption appears ABOVE graphic; figure captions normally go below.")
        if cap_m and lbl_m and lbl_m.start() < cap_m.start():
            errors.append(f"{fname} Figure #{idx}: \\label{{{lbl_m.group(1)}}} appears BEFORE \\caption (causes wrong figure numbers).")
        if cap_m:
            cap_head = cap_m.group(1).strip()[:40]
            if not cap_head.startswith("\\textbf{"):
                notes.append(f"{fname} Figure #{idx}: Caption does not start with a bold takeaway (\\textbf{{...}}).")

        # Check raster plot files
        for gm in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", blk):
            gpath = gm.group(1).strip().lower()
            if gpath.endswith((".png", ".jpg", ".jpeg")) and any(k in gpath for k in ["plot", "curve", "chart", "ablat", "scal"]):
                warns.append(f"{fname} Figure #{idx}: Raster image `{gpath}` looks like a data plot; export vector .pdf instead.")


def check_layout_and_refs(file_texts: Dict[Path, str], errors: List[str], warns: List[str], notes: List[str]) -> None:
    all_labels: Dict[str, str] = {}
    all_refs: Set[str] = set()
    bare_cites = 0

    for p, txt in file_texts.items():
        fname = p.name
        for m in re.finditer(r"\\label\{([^}]+)\}", txt):
            lbl = m.group(1).strip()
            if lbl in all_labels:
                errors.append(f"{fname}: Duplicate \\label{{{lbl}}} (also in {all_labels[lbl]}).")
            all_labels[lbl] = fname

        for m in re.finditer(r"\\(?:ref|cref|Cref|eqref|autoref|pageref)\{([^}]+)\}", txt):
            for key in m.group(1).split(","):
                k = key.strip()
                if k:
                    all_refs.add(k)

        # Layout hacking detection
        for m in re.finditer(r"\\vspace\*?\{-([0-9.]+)\s*(pt|em|mm|cm)\}", txt):
            val, unit = float(m.group(1)), m.group(2)
            if (unit == "pt" and val >= 10) or (unit == "em" and val >= 1.0) or (unit == "mm" and val >= 4) or (unit == "cm" and val >= 0.4):
                warns.append(f"{fname}: Aggressive negative spacing `\\vspace{{-{m.group(1)}{unit}}}` may trigger desk-reject.")
        if re.search(r"\\renewcommand\{\\baselinestretch\}", txt):
            warns.append(f"{fname}: \\baselinestretch override detected; verify venue formatting rules.")

        # Bare space before \cite instead of non-breaking ~
        bare_cites += len(re.findall(r"[A-Za-z0-9)\]]\s+\\cite[a-z]*\{", txt))

    # Undefined refs
    for r in sorted(all_refs):
        if r not in all_labels:
            errors.append(f"Cross-ref: Undefined reference `{r}` (no matching \\label found).")

    # Unreferenced fig/tab labels
    for lbl, fname in sorted(all_labels.items()):
        if lbl not in all_refs and lbl.startswith(("fig:", "tab:", "alg:")):
            warns.append(f"{fname}: Unreferenced float label `\\label{{{lbl}}}` — cite it in the main text or remove.")

    if bare_cites > 0:
        notes.append(f"Typography: {bare_cites} \\cite{{}} occurrence(s) preceded by normal space instead of non-breaking `~\\cite{{}}`.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit CS/CV/RL LaTeX paper structure, tables, figures, and cross-references.")
    parser.add_argument("inputs", nargs="+", help="main.tex, section .tex files, or paper directory.")
    args = parser.parse_args()

    tex_files = resolve_tex_files(args.inputs)
    if not tex_files:
        print("[ERROR] No .tex files found.", file=sys.stderr)
        return 1

    file_texts: Dict[Path, str] = {}
    for p in tex_files:
        file_texts[p] = strip_comments(p.read_text(encoding="utf-8", errors="replace"))

    errors: List[str] = []
    warns: List[str] = []
    notes: List[str] = []

    combined = "\n\n".join(file_texts.values())
    check_related_work(combined, errors, warns, notes)
    for p, txt in file_texts.items():
        check_tables(txt, p.name, errors, warns, notes)
        check_figures(txt, p.name, errors, warns, notes)
    check_layout_and_refs(file_texts, errors, warns, notes)

    print(f"\n=== check_latex_structure ({len(tex_files)} .tex file(s)) ===")
    for e in errors:
        print(f"  [ERROR] {e}")
    for w in warns:
        print(f"  [WARN]  {w}")
    for n in notes:
        print(f"  [NOTE]  {n}")
    if not errors and not warns:
        print("  [PASS]  Zero structural errors and warnings.")

    print(f"\nSummary: {len(errors)} ERROR(s), {len(warns)} WARN(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
