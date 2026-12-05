#!/usr/bin/env python3
"""Count what each step holds, for the status table in the process README (spec-lifecycle, loop part 6: carry).

Counts: requirements and process steps (step 1), decisions, interfaces and operations (step 2), stories and
criteria main and corner (step 3), texts in texts.json (step 4), and the questions per file: every
markdown table with an Approver column whose rows start with a question id (A1, S2, Q10) whose
letter is in question_letters of lifecycle.yaml. A question is open when its Approver cell is empty or starts with open,
proposed, pending, tbd, ? or -. Validation rounds are counted per round folder under the validation folder.

The carrier agent runs this after carrying decisions and copies the numbers into README.md and JOURNAL.md,
so the counts in the prose and the tables always come from the files.

Never fails: exit code 0, unless the folder does not exist.

Examples:
  python3 counts.py path/to/process            # a markdown table
  python3 counts.py path/to/process --json
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lifecycle_common import (all_stories, base_parser, definition_id, folder, load_config, load_structured,  # noqa: E402
                              openapi_files, operations, read, rel, tables, walk)

OPEN = re.compile(r"^\s*(open|proposed|pending|tbd|to decide|\?|-+)?\s*$|^\s*(open|proposed|pending|tbd|to decide|\?)\b", re.I)


def ids(cfg, kind, where):
    prefix = cfg["prefixes"].get(kind)
    found = set()
    if not prefix:
        return found
    cov = re.compile(r"^#{1,6}\s.*\b(coverage|covered|covers|trace|traces|traceability|index)\b", re.I)
    for p in walk(folder(cfg, where), cfg, {".md"}):
        if p.name.upper() == "QUESTIONS.MD":
            continue
        in_cov, lvl_cov = False, 0
        for ln in (read(p) or "").splitlines():
            h = re.match(r"^(#{1,6})\s", ln)
            if h:
                if cov.match(ln):
                    in_cov, lvl_cov = True, len(h.group(1))
                elif in_cov and len(h.group(1)) <= lvl_cov:
                    in_cov = False
            if in_cov and ln.strip().startswith("|"):
                continue
            d = definition_id(ln, prefix)
            if d:
                found.add(d[0])
    return found


def questions(path, letters):
    answered = opened = 0
    open_ids = []
    for header, rows in tables(read(path) or ""):
        col = next((i for i, h in enumerate(header) if re.search(r"approver", h, re.I)), None)
        if col is None:
            continue
        for _, cells in rows:
            first = cells[0].strip().strip("*") if cells else ""
            if not re.fullmatch(r"[A-Z]\d+", first) or (letters and first[0] not in letters):
                continue
            val = cells[col] if col < len(cells) else ""
            if OPEN.match(val):
                opened += 1
                open_ids.append(cells[0].strip("* "))
            else:
                answered += 1
    return answered, opened, open_ids


def count_texts(node):
    if isinstance(node, dict):
        return sum(count_texts(v) for v in node.values())
    if isinstance(node, list):
        return sum(count_texts(v) for v in node)
    return 1 if isinstance(node, str) else 0


def main():
    ap = base_parser(__doc__)
    args = ap.parse_args()
    cfg = load_config(args)
    stories = all_stories(cfg)
    crit = [c for s in stories for c in s["criteria"]]
    texts = 0
    for p in walk(folder(cfg, "ux"), cfg, {".json"}):
        if p.name == "texts.json":
            data, err = load_structured(p)
            texts += count_texts(data) if not err else 0
    ops = sum(1 for _, spec in openapi_files(cfg) for _ in operations(spec))
    res = {
        "requirements": len(ids(cfg, "requirement", "requirements")),
        "process steps": len(ids(cfg, "process_step", "requirements")),
        "decisions": len(ids(cfg, "decision", "architecture")),
        "interfaces": len(ids(cfg, "interface", "architecture")),
        "operations": ops,
        "stories": len(stories),
        "stories by priority": {k: sum(1 for s in stories if s["priority"] == k) for k in ("P1", "P2", "P3")},
        "criteria": len(crit),
        "criteria main": sum(1 for c in crit if c["mark"] == "main"),
        "criteria corner": sum(1 for c in crit if c["mark"] == "corner"),
        "criteria unmarked": sum(1 for c in crit if c["mark"] not in ("main", "corner")),
        "texts": texts,
        "questions": {},
    }
    for p in walk(cfg["root"], cfg, {".md"}):
        a, o, oid = questions(p, set(cfg.get("question_letters") or []))
        if a or o:
            res["questions"][rel(cfg, p)] = {"answered": a, "open": o, "open ids": oid}
    if args.json:
        print(json.dumps(res, indent=2))
        return
    print(f"Counts for {cfg['root']}\n")
    print("| What | Count |\n|---|---|")
    for k, v in res.items():
        if k == "questions":
            continue
        if isinstance(v, dict):
            v = ", ".join(f"{kk} {vv}" for kk, vv in v.items())
        print(f"| {k} | {v} |")
    if res["questions"]:
        print("\n| Questions file | Answered | Open | Open ids |\n|---|---|---|---|")
        for f, q in res["questions"].items():
            shown = ", ".join(q["open ids"][:15]) + (" ..." if len(q["open ids"]) > 15 else "")
            print(f"| {f} | {q['answered']} | {q['open']} | {shown} |")


if __name__ == "__main__":
    main()
