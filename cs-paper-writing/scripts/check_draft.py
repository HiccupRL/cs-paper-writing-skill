#!/usr/bin/env python3
"""
check_draft.py — Automated prose, style, anti-defensive, and De-AI checker
for CS / CV / RL academic paper drafts (.tex or .md).

Zero external dependencies (Python 3 stdlib only).
Thresholds are calibrated against 60 CVPR/ICCV/NeurIPS award papers.
"""

import argparse
import os
import re
import sys
from pathlib import Path
from typing import List, Tuple

BOILERPLATE_PATTERNS: List[Tuple[str, str]] = [
    (r"\bin recent years\b", "Generic opener ('in recent years'); start with the concrete task or milestone."),
    (r"\bhas attracted (increasing|growing|widespread|significant) attention\b", "Generic attention boilerplate."),
    (r"\bhave achieved (remarkable|tremendous|unprecedented|great) success\b", "Generic success boilerplate."),
    (r"\bextensive experiments (demonstrate|show|verify|validate|confirm) the effectiveness\b", "Boilerplate results claim; state the concrete benchmark and margin instead."),
    (r"\bpaves? the way (for|toward|towards)\b", "AI cliché ('paves the way')."),
    (r"\bopens? new avenues?\b", "Generic impact ending ('opens new avenues')."),
    (r"\bdelve(s|d|ing)?\b", "High-frequency AI cliché ('delve')."),
    (r"\btapestry\b", "High-frequency AI cliché ('tapestry')."),
    (r"\btestament to\b", "High-frequency AI cliché ('testament to')."),
    (r"\bgame[- ]changer\b", "Theatrical cliché ('game-changer')."),
    (r"\bparadigm shift\b", "Inflated phrasing ('paradigm shift') unless formally justified."),
    (r"\bplays? a (crucial|pivotal|vital|paramount) role\b", "Empty filler ('plays a crucial role')."),
    (r"\bit is worth noting that\b", "Filler throat-clearing ('it is worth noting that'); delete."),
    (r"\bit should be (noted|emphasized|pointed out) that\b", "Filler throat-clearing; state the claim directly."),
    (r"\bmeticulous(ly)?\b", "High-frequency AI adjective ('meticulous')."),
    (r"\bholistic\b", "Vague AI adjective ('holistic'); name the concrete property."),
    (r"\bintricate\b", "Vague AI adjective ('intricate')."),
    (r"\bsynerg(y|istic)\b", "Buzzword ('synergy'); explain the exact interaction mechanism."),
]

DEFENSIVE_PATTERNS: List[Tuple[str, str]] = [
    (r"\bwe do not claim\b", "Defensive negative scope framing; state positively what IS shown."),
    (r"\bthis is not meant to imply\b", "Defensive disclaimer; reframe constructively."),
    (r"\b(might|may|could) (potentially|possibly)\b", "Hedge stacking; remove redundant modal/adverb."),
    (r"\bsomewhat tends? to\b", "Double hedging; replace with calibrated evidence."),
    (r"\bto the best of our knowledge\b", "Soft cliché; omit or assert scoped novelty cleanly."),
    (r"\balbeit with (some|certain) limitations\b", "Defensive caveat; move limitations to the Limitations section."),
]

WEAK_RESULT_OPENERS: List[Tuple[str, str]] = [
    (r"(^|[.!?]\s+)(Table|Tab\.|Figure|Fig\.)\s+~?\\?(?:ref|cref)?\{?[\w:.-]+\}?\s+(shows?|presents?|reports?|illustrates?|summarizes?)\b",
     "Weak passive opener ('Table X shows...'); lead with the empirical claim first."),
    (r"(^|[.!?]\s+)As shown in\s+(Table|Tab\.|Figure|Fig\.)",
     "Prefer claim-first opening over 'As shown in Table/Fig.'."),
]

CONNECTORS = {
    "however", "therefore", "thus", "hence", "moreover", "furthermore",
    "consequently", "nevertheless", "nonetheless", "additionally", "meanwhile",
}

PARTICIPIAL_TAIL_RE = re.compile(
    r",\s+(making|enabling|leading|resulting|ensuring|achieving|allowing|providing|"
    r"demonstrating|yielding|highlighting|underscoring|facilitating|enhancing|improving|"
    r"extending|bringing|offering|showing)\b[^.!?]*[.!?]?$",
    re.IGNORECASE,
)

EVALUATIVE_WORDS_RE = re.compile(
    r"\b(outperforms?|surpasses?|exceeds?|beats?|faster|slower|smaller|lighter|cheaper|"
    r"reduces?|eliminates?|first|state-of-the-art|sota|superior|higher|lower|gains?)\b",
    re.IGNORECASE,
)

TODO_RE = re.compile(r"(\\TODO\s*\{[^}]*\}|\\todo\s*\{[^}]*\}|\[TODO[^\]]*\]|\?\?\?)")


def strip_latex_comments(text: str) -> str:
    lines = []
    for line in text.splitlines():
        # Strip unescaped % comments
        m = re.search(r"(?<!\\)%", line)
        if m:
            line = line[:m.start()]
        lines.append(line)
    return "\n".join(lines)


def latex_to_prose(text: str) -> str:
    s = strip_latex_comments(text)
    # Remove non-prose environments (tables, figures, equations, algorithms, bib)
    for env in ["equation", "equation*", "align", "align*", "gather", "gather*",
                "tabular", "tabular*", "algorithm", "algorithm2e", "tikzpicture",
                "lstlisting", "verbatim"]:
        s = re.sub(rf"\\begin\{{{re.escape(env)}\}}.*?\\end\{{{re.escape(env)}\}}", " ", s, flags=re.S)
    # Remove display math
    s = re.sub(r"\\\[.*?\\\]", " ", s, flags=re.S)
    s = re.sub(r"\$\$.*?\$\$", " ", s, flags=re.S)
    # Replace inline math with placeholder token
    s = re.sub(r"\$[^$\n]+\$", " MATH ", s)
    # Remove captions and headings from prose sentence analysis
    s = re.sub(r"\\(section|subsection|subsubsection|paragraph|caption|label|bibliography|bibliographystyle|usepackage|documentclass|input|include)\*?(\[[^\]]*\])?\{[^}]*\}", " ", s)
    # Replace citations and refs with single tokens
    s = re.sub(r"~?\\(?:cite[a-z]*|cref|Cref|ref|eqref|autoref)\*?(\[[^\]]*\])?\{[^}]*\}", " REF", s)
    # Unwrap common formatting commands
    for _ in range(3):
        s = re.sub(r"\\(?:textbf|textit|emph|texttt|text|mathrm|underline)\{([^{}]*)\}", r"\1", s)
    # Remove remaining commands without braces or simple commands
    s = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?", " ", s)
    s = re.sub(r"[{}]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def split_sentences(prose: str) -> List[str]:
    # Protect common abbreviations
    protected = re.sub(
        r"\b(Fig|Tab|Sec|Eq|App|Alg|et al|e\.g|i\.e|vs|Dr|Prof|No|Ref|resp)\.",
        r"\1<DOT>",
        prose,
    )
    # Protect decimal numbers
    protected = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", protected)
    raw = re.split(r"(?<=[.!?])\s+", protected)
    sents = []
    for r in raw:
        sent = r.replace("<DOT>", ".").strip()
        if len(sent.split()) >= 3:
            sents.append(sent)
    return sents


def infer_section(path: Path, explicit: str) -> str:
    if explicit != "auto":
        return explicit
    name = path.name.lower()
    if "abs" in name:
        return "abstract"
    if "intro" in name:
        return "intro"
    if "relat" in name:
        return "related"
    if "method" in name or "approach" in name or "prelim" in name:
        return "method"
    if "exp" in name or "eval" in name or "result" in name:
        return "experiments"
    if "concl" in name or "limit" in name or "disc" in name:
        return "conclusion"
    return "full"


def audit_file(path: Path, section_mode: str) -> Tuple[int, int]:
    raw_text = path.read_text(encoding="utf-8", errors="replace")
    clean_lines = strip_latex_comments(raw_text).splitlines()
    section = infer_section(path, section_mode)

    errors: List[str] = []
    warns: List[str] = []
    notes: List[str] = []

    # Line-level checks
    for idx, line in enumerate(clean_lines, start=1):
        # 1. TODO markers
        for m in TODO_RE.finditer(line):
            errors.append(f"L{idx}: Unresolved placeholder `{m.group(0)}`")

        # 2. Em-dashes (ignore LaTeX tabular/comments/numeric en-dashes 2--4)
        if "—" in line or "---" in line or re.search(r"\s--\s", line):
            msg = f"L{idx}: Em-dash / spaced dash detected; rewrite with colon, comma, parentheses, or short sentence."
            if section in ("abstract", "intro"):
                errors.append(msg)
            else:
                warns.append(msg)

        # 3. Boilerplate / AI clichés
        for pat, desc in BOILERPLATE_PATTERNS:
            if re.search(pat, line, re.IGNORECASE):
                errors.append(f"L{idx}: AI cliché/boilerplate — {desc} | `{line.strip()[:90]}`")

        # 4. Defensive writing
        for pat, desc in DEFENSIVE_PATTERNS:
            if re.search(pat, line, re.IGNORECASE):
                warns.append(f"L{idx}: Defensive phrasing — {desc}")

        # 5. Section-specific line rules
        if section == "abstract":
            if re.search(r"\\cite[a-z]*\{", line):
                errors.append(f"L{idx}: Citation inside Abstract (keep abstract self-contained).")
            if re.search(r"\bour key insight is\b", line, re.IGNORECASE):
                errors.append(f"L{idx}: Avoid 'our key insight is' formula in Abstract; state the observation directly.")
            if re.search(r"\blimitation(s)?\b", line, re.IGNORECASE):
                warns.append(f"L{idx}: Mention of limitations in Abstract; move to Limitations section.")

        if section == "intro":
            if re.search(r"\b(learning rate|batch size|adamw?|rtx\s*\d+|a100|h100|v100|gpu hours?)\b", line, re.IGNORECASE):
                warns.append(f"L{idx}: Implementation detail in Introduction; move to Experiments Setup or Appendix.")
            if re.search(r"\b(a limitation of our|our limitation|limitations include)\b", line, re.IGNORECASE):
                warns.append(f"L{idx}: Self-limitation in Introduction; move to Limitations section.")

        if section == "experiments":
            for pat, desc in WEAK_RESULT_OPENERS:
                if re.search(pat, line):
                    warns.append(f"L{idx}: {desc}")

    # Prose-level statistical checks
    prose = latex_to_prose(raw_text)
    words = re.findall(r"[A-Za-z0-9'-]+", prose)
    word_count = len(words)
    sents = split_sentences(prose)
    sent_count = len(sents)

    if sent_count > 0 and word_count > 0:
        sent_lens = [len(s.split()) for s in sents]
        mean_len = sum(sent_lens) / sent_count
        short_flags = [l <= 12 for l in sent_lens]

        # Check runs of >= 3 consecutive short sentences
        run = 0
        max_run = 0
        for flag in short_flags:
            run = run + 1 if flag else 0
            max_run = max(max_run, run)
        if max_run >= 3:
            warns.append(f"Style: {max_run} consecutive short sentences (<=12 words); merge bare facts with causal/contrastive clauses.")

        # Check overly long sentences
        long_sents = [l for l in sent_lens if l > 45]
        if long_sents:
            warns.append(f"Style: {len(long_sents)} sentence(s) exceed 45 words (max {max(long_sents)}w); consider splitting.")

        # Key insight formula count in intro
        insight_hits = len(re.findall(r"\bour key insight is\b", prose, re.IGNORECASE))
        if section == "intro" and insight_hits > 1:
            warns.append(f"Style: 'our key insight is' used {insight_hits} times in Intro (use 0, max 1).")

        # Participial tails
        tail_hits = [s for s in sents if PARTICIPIAL_TAIL_RE.search(s)]
        tail_ratio = len(tail_hits) / sent_count
        tail_cap = 0.25 if section == "abstract" else 0.20
        if len(tail_hits) >= 2 and tail_ratio > tail_cap:
            warns.append(
                f"De-AI: {len(tail_hits)}/{sent_count} ({tail_ratio:.0%}) sentences end with trailing participial clauses "
                f"(', making/enabling/...'; award-paper median is 8%, p90 <= {tail_cap:.0%})."
            )

        # Logical connectors
        conn_count = sum(1 for w in words if w.lower() in CONNECTORS)
        conn_per_100 = conn_count * 100.0 / word_count
        if section == "abstract" and conn_count > 1:
            warns.append(f"Style: {conn_count} logical connectors in Abstract (award-paper target <= 1).")
        elif section == "intro" and conn_per_100 > 1.6:
            warns.append(f"Style: {conn_per_100:.2f} logical connectors per 100 words in Intro (p90 <= 1.4).")

        # Word count bounds
        if section == "abstract":
            if word_count < 110 or word_count > 240:
                warns.append(f"Length: Abstract has {word_count} words (award-paper p10-p90: 132-219 words).")
        elif section == "intro":
            if word_count > 1050:
                warns.append(f"Length: Introduction has {word_count} words (award-paper p10-p90: 430-900 words).")

        # Numbers & evaluative words
        num_count = len(re.findall(r"\b\d+(?:\.\d+)?%?(?:x|×)?\b", prose))
        eval_count = len(EVALUATIVE_WORDS_RE.findall(prose))
        if section == "abstract" and eval_count == 0 and num_count == 0:
            notes.append("Promotion: Abstract contains no evaluative claim or headline number; verify evidence strength.")

        notes.append(
            f"Metrics [{section}]: words={word_count}, sents={sent_count}, mean_len={mean_len:.1f}w, "
            f"connectors={conn_count} ({conn_per_100:.2f}/100w), participial_tails={len(tail_hits)} ({tail_ratio:.0%}), "
            f"numbers={num_count}, evaluative_terms={eval_count}"
        )

    # Print report
    print(f"\n=== check_draft: {path} (section={section}) ===")
    for e in errors:
        print(f"  [ERROR] {e}")
    for w in warns:
        print(f"  [WARN]  {w}")
    for n in notes:
        print(f"  [NOTE]  {n}")
    if not errors and not warns:
        print("  [PASS]  Zero errors and zero warnings.")
    return len(errors), len(warns)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit CS/CV/RL paper drafts for style, De-AI, and anti-defensive rules.")
    parser.add_argument("files", nargs="+", help="One or more .tex or .md files to check.")
    parser.add_argument(
        "--section",
        default="auto",
        choices=["auto", "abstract", "intro", "related", "method", "experiments", "conclusion", "full"],
        help="Section rule profile (default: auto-detect from filename).",
    )
    args = parser.parse_args()

    total_err = 0
    total_warn = 0
    for f in args.files:
        p = Path(f)
        if not p.exists():
            print(f"[ERROR] File not found: {p}", file=sys.stderr)
            total_err += 1
            continue
        e, w = audit_file(p, args.section)
        total_err += e
        total_warn += w

    print(f"\nSummary: {total_err} ERROR(s), {total_warn} WARN(s)")
    return 1 if total_err > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
