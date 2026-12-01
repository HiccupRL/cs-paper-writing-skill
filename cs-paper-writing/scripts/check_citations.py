#!/usr/bin/env python3
"""
check_citations.py — BibTeX consistency, hygiene, and optional online verification
via Crossref / arXiv APIs (zero external dependencies, Python 3 stdlib only).
"""

import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Dict, List, Set, Tuple


def strip_comments(text: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", ln) for ln in text.splitlines())


def collect_tex_files(target: Path) -> List[Path]:
    if target.is_dir():
        return sorted(target.rglob("*.tex"))
    return [target]


def extract_cited_keys(tex_files: List[Path]) -> Set[str]:
    keys: Set[str] = set()
    cite_re = re.compile(r"\\(?:[a-zA-Z]*cite[a-zA-Z]*)\*?(?:\[[^\]]*\])*\{([^}]+)\}")
    for p in tex_files:
        txt = strip_comments(p.read_text(encoding="utf-8", errors="replace"))
        for m in cite_re.finditer(txt):
            for raw in m.group(1).split(","):
                k = raw.strip()
                if k:
                    keys.add(k)
    return keys


def parse_bibtex(bib_path: Path) -> Tuple[Dict[str, Dict[str, str]], List[str]]:
    raw = bib_path.read_text(encoding="utf-8", errors="replace")
    entries: Dict[str, Dict[str, str]] = {}
    duplicates: List[str] = []

    entry_starts = list(re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", raw))
    for idx, m in enumerate(entry_starts):
        etype = m.group(1).lower()
        if etype in ("comment", "preamble", "string"):
            continue
        key = m.group(2).strip()
        start = m.end()
        end = entry_starts[idx + 1].start() if idx + 1 < len(entry_starts) else len(raw)
        body = raw[start:end]

        fields: Dict[str, str] = {"_type": etype}
        # Match simple single-level {value} or "value" or bare numbers
        for fm in re.finditer(r"(\w+)\s*=\s*(?:\{((?:[^{}]|\{[^{}]*\})*)\}|\"([^\"]*)\"|(\d+))", body, re.S):
            fname = fm.group(1).lower()
            val = fm.group(2) if fm.group(2) is not None else (fm.group(3) if fm.group(3) is not None else fm.group(4))
            fields[fname] = re.sub(r"\s+", " ", val.strip())

        if key in entries:
            duplicates.append(key)
        entries[key] = fields
    return entries, duplicates


def normalize_title(s: str) -> str:
    s = re.sub(r"[{}]", "", s)
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def verify_entry_online(key: str, fields: Dict[str, str]) -> Tuple[str, str]:
    title = fields.get("title", "")
    if not title:
        return "WARN", "Missing title; cannot verify online."
    norm_t = normalize_title(title)

    # 1. Check arXiv eprint if present
    eprint = fields.get("eprint", "")
    if not eprint:
        m = re.search(r"arXiv[:\s]*(\d{4}\.\d{4,5})", fields.get("journal", "") + " " + fields.get("url", ""), re.I)
        if m:
            eprint = m.group(1)

    if eprint:
        url = f"http://export.arxiv.org/api/query?id_list={urllib.parse.quote(eprint)}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "cs-paper-writing-skill/1.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                xml_txt = resp.read().decode("utf-8", errors="ignore")
                titles = re.findall(r"<title>(.*?)</title>", xml_txt, re.S)
                if len(titles) >= 2:
                    found = normalize_title(titles[1])
                    if norm_t[:25] in found or found[:25] in norm_t:
                        return "OK", f"Verified on arXiv ({eprint})."
                    return "WARN", f"arXiv {eprint} title mismatch: `{titles[1].strip()[:70]}`"
        except Exception as e:
            return "NOTE", f"arXiv lookup skipped ({str(e)[:40]})."

    # 2. Query OpenAlex by title (generous rate limits, strong CS/ML/CV coverage)
    q = urllib.parse.quote(re.sub(r"[{}]", "", title))
    oa_url = f"https://api.openalex.org/works?search={q}&per-page=1"
    try:
        req = urllib.request.Request(oa_url, headers={"User-Agent": "cs-paper-writing-skill/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="ignore"))
            results = data.get("results", [])
            if results:
                oa_title = results[0].get("title") or ""
                found = normalize_title(oa_title)
                t_tokens = set(norm_t.split())
                f_tokens = set(found.split())
                overlap = len(t_tokens & f_tokens) / max(1, len(t_tokens))
                if overlap >= 0.75:
                    oa_year = results[0].get("publication_year")
                    bib_year = fields.get("year", "")
                    if oa_year and bib_year and abs(int(oa_year) - int(bib_year)) > 1:
                        return "WARN", f"Verified on OpenAlex but year differs (bib={bib_year}, OpenAlex={oa_year})."
                    return "OK", f"Verified on OpenAlex (overlap={overlap:.0%}, year={oa_year})."
    except Exception:
        pass

    # 3. Fallback to Crossref by title
    url = f"https://api.crossref.org/works?query.title={q}&rows=1"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "cs-paper-writing-skill/1.0 (mailto:research@example.org)"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="ignore"))
            items = data.get("message", {}).get("items", [])
            if items:
                cr_title = " ".join(items[0].get("title", []))
                found = normalize_title(cr_title)
                t_tokens = set(norm_t.split())
                f_tokens = set(found.split())
                overlap = len(t_tokens & f_tokens) / max(1, len(t_tokens))
                if overlap >= 0.75:
                    cr_year = (items[0].get("issued", {}).get("date-parts", [[None]])[0][0])
                    bib_year = fields.get("year", "")
                    if cr_year and bib_year and str(cr_year) != str(bib_year):
                        return "WARN", f"Verified on Crossref but year differs (bib={bib_year}, Crossref={cr_year})."
                    return "OK", f"Verified on Crossref (overlap={overlap:.0%})."
                return "WARN", f"Closest match low overlap ({overlap:.0%}): `{cr_title[:70]}`"
            return "WARN", "No OpenAlex/Crossref match found — double-check citation is not hallucinated."
    except Exception as e:
        return "NOTE", f"Online lookup skipped ({str(e)[:45]})."


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify LaTeX citations against BibTeX and optional online APIs.")
    parser.add_argument("target", help="Paper directory or .tex file.")
    parser.add_argument("--bib", required=True, help="Path to references.bib.")
    parser.add_argument("--verify-online", action="store_true", help="Verify cited entries against arXiv / Crossref APIs.")
    parser.add_argument("--max-online", type=int, default=30, help="Max entries to verify online (default: 30).")
    args = parser.parse_args()

    tex_files = collect_tex_files(Path(args.target))
    bib_path = Path(args.bib)
    if not tex_files:
        print(f"[ERROR] No .tex files found at {args.target}", file=sys.stderr)
        return 1
    if not bib_path.exists():
        print(f"[ERROR] BibTeX file not found: {bib_path}", file=sys.stderr)
        return 1

    cited = extract_cited_keys(tex_files)
    entries, duplicates = parse_bibtex(bib_path)

    errors: List[str] = []
    warns: List[str] = []
    notes: List[str] = []

    for d in duplicates:
        errors.append(f"Duplicate BibTeX key: `{d}`")

    missing = sorted(k for k in cited if k not in entries)
    for k in missing:
        errors.append(f"Missing BibTeX entry for cited key: `{k}`")

    unused = sorted(k for k in entries if k not in cited)
    if unused:
        notes.append(f"{len(unused)} unused BibTeX entry(ies) in {bib_path.name}: {', '.join(unused[:8])}{' ...' if len(unused) > 8 else ''}")

    arxiv_keys = []
    for k in sorted(cited & set(entries.keys())):
        f = entries[k]
        for req_field in ("title", "author", "year"):
            if not f.get(req_field):
                warns.append(f"Entry `{k}` missing `{req_field}`.")
            elif any(tok in f[req_field].upper() for tok in ("TODO", "????", "20XX")):
                errors.append(f"Entry `{k}` has placeholder in `{req_field}`: `{f[req_field]}`")
        if "arxiv" in (f.get("journal", "") + f.get("booktitle", "") + f.get("archiveprefix", "")).lower():
            arxiv_keys.append(k)

    if arxiv_keys:
        notes.append(
            f"{len(arxiv_keys)} cited arXiv preprint(s) ({', '.join(arxiv_keys[:8])}{' ...' if len(arxiv_keys) > 8 else ''}) "
            "— check if published at NeurIPS/ICML/ICLR/CVPR and upgrade BibTeX."
        )

    if args.verify_online:
        to_check = sorted(cited & set(entries.keys()))[: args.max_online]
        print(f"Running online verification for {len(to_check)} cited entry(ies)...")
        for k in to_check:
            status, msg = verify_entry_online(k, entries[k])
            if status == "WARN":
                warns.append(f"Online [{k}]: {msg}")
            elif status == "NOTE":
                notes.append(f"Online [{k}]: {msg}")
            else:
                notes.append(f"Online [{k}]: {msg}")
            time.sleep(0.25)

    print(f"\n=== check_citations ({len(tex_files)} .tex, {len(cited)} cited, {len(entries)} bib entries) ===")
    for e in errors:
        print(f"  [ERROR] {e}")
    for w in warns:
        print(f"  [WARN]  {w}")
    for n in notes:
        print(f"  [NOTE]  {n}")
    if not errors and not warns:
        print("  [PASS]  All cited keys resolved cleanly with required metadata.")

    print(f"\nSummary: {len(errors)} ERROR(s), {len(warns)} WARN(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
