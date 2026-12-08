#!/usr/bin/env python3
"""Recall check for a directory of notes and its index file.

Question it answers: after you reorganise the notes (merge, rename, split,
move between folders, rewrite the index), does each fixed question still lead
to the right note?

Usage:
    python3 tools/notes_recall_check.py --json > before.json
    ... reorganise ...
    python3 tools/notes_recall_check.py --compare before.json

    # your own notes, index inside the notes folder:
    python3 tools/notes_recall_check.py --notes-dir my-notes \\
        --index my-notes/INDEX.md --eval-set my-evalset.json

For every question in the eval set the script checks:
  EXISTS     the expected note file is present
  INDEXED    the index file links to it
  RETRIEVED  ranking all notes by how well they match the question text,
             the expected note is within the top K
  ANSWER     the note still contains each required phrase

Notes are found recursively, so theme folders under the notes directory work.
A note is identified by its file name without ".md"; two notes with the same
name in different folders are an integrity problem. The index file itself is
never treated as a note. Links are resolved relative to the index file, so
"lessons/briefs/x.md" from a top-level README, "briefs/x.md" from an index in
the notes folder and a bare "x.md" all work.

Integrity checks: every note is linked exactly once from the index, every link
from the index into the notes directory points at an existing note, and note
names are unique. With --require-sections, every note must also have a "# "
title and the fixed section headings used in this repository (or the headings
given with --section).

Ranking is a small, deterministic term-overlap score: question words (minus
stop words, lightly stemmed) are weighted by how rare they are across the
notes, and a hit in the title counts more than a hit in the body. No network,
no model, standard library only.

Exit status is 1 if any item fails, if there is an integrity problem, or
(with --compare) if an item that passed before now fails (a regression). Exit
status 2 means the eval set, the --compare file or an input path is unusable;
the script prints one "error:" line instead of a traceback.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = ("## What happened", "## What changed", "## What enforces it", "## Where it still fails")
STOP = set("""a an and are as at be but by do does for from had has have how i if in is it its
of on or our so than that the their then there these they this to was we were what when where
which who why will with you your not no can should would could about into over under after
before again also more most other some such only own same too very""".split())
TITLE_W, BODY_W = 4.0, 1.0
LINK = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")


def stem(word: str) -> str:
    for suffix in ("ing", "ed", "es", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 4:
            return word[: -len(suffix)]
    return word


def terms(text: str) -> set[str]:
    return {stem(w) for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP and len(w) > 2}


class Note:
    def __init__(self, path: Path, root: Path):
        self.slug = path.stem
        self.rel = path.relative_to(root).as_posix()
        self.text = path.read_text(encoding="utf-8")
        lines = self.text.splitlines()
        self.title = next((l[2:].strip() for l in lines if l.startswith("# ")), "")
        self.norm = " ".join(self.text.lower().split())
        self.t_title = terms(self.title or self.slug.replace("-", " "))
        self.t_all = terms(self.text)

    def shape_problems(self, sections) -> list[str]:
        lines = self.text.splitlines()
        out = [] if self.title else ["no '# ' title"]
        return out + [f"missing section '{h}'" for h in sections if h not in lines]


def index_links(index_path: Path, notes_dir: Path) -> list[str]:
    """Names of the notes the index links to, resolved relative to the index file."""
    base, notes_root, index = index_path.resolve().parent, notes_dir.resolve(), index_path.resolve()
    slugs = []
    for target in LINK.findall(index_path.read_text(encoding="utf-8")):
        target = unquote(target.split("#", 1)[0])
        if not target.endswith(".md") or re.match(r"^[a-z][a-z0-9+.-]*:", target):
            continue
        resolved = (base / target).resolve()
        if resolved != index and notes_root in resolved.parents:
            slugs.append(resolved.stem)
    return slugs


def load(notes_dir: Path, index_path: Path, sections=None):
    root, index_resolved = notes_dir.resolve(), index_path.resolve()
    notes, problems = {}, []
    for p in sorted(root.rglob("*.md")):
        if p.resolve() == index_resolved:
            continue
        note = Note(p, root)
        if note.slug in notes:
            problems.append(f"duplicate note name: {notes[note.slug].rel} and {note.rel}")
            continue
        notes[note.slug] = note
    if index_path.is_file():
        links = index_links(index_path, notes_dir)
    else:
        links = []
        problems.append(f"index file missing: {index_path}")
    for slug in sorted(notes):
        n = links.count(slug)
        if n != 1:
            problems.append(f"{notes[slug].rel} is linked {n} times from the index (want 1)")
        if sections is not None:
            problems += [f"{notes[slug].rel}: {p}" for p in notes[slug].shape_problems(sections)]
    problems += [f"index links to missing note: {s}.md" for s in sorted(set(links) - set(notes))]
    return notes, links, problems


def rank(notes: dict[str, Note], question: str) -> list[tuple[str, float]]:
    q = terms(question)
    n = len(notes)
    df = {t: sum(1 for m in notes.values() if t in m.t_all) for t in q}
    scores = []
    for slug, note in notes.items():
        s = 0.0
        for term in q:
            if df[term] == 0:
                continue
            idf = math.log(1 + n / df[term])
            if term in note.t_title:
                s += TITLE_W * idf
            if term in note.t_all:
                s += BODY_W * idf
        scores.append((slug, round(s, 4)))
    return sorted(scores, key=lambda r: (-r[1], r[0]))


def evaluate(item: dict, notes, links, top_k: int) -> dict:
    target, reasons = item["target"], []
    ranking = rank(notes, item["question"])
    position = next((i for i, (s, _) in enumerate(ranking, 1) if s == target), None)
    if target not in notes:
        reasons.append("EXISTS: no such note")
    else:
        if target not in links:
            reasons.append("INDEXED: not linked from the index")
        if position is None or position > top_k or ranking[position - 1][1] == 0:
            reasons.append(f"RETRIEVED: rank {position}, top-{top_k} is {[s for s, _ in ranking[:top_k]]}")
        for phrase in item.get("phrases", []):
            if " ".join(phrase.lower().split()) not in notes[target].norm:
                reasons.append(f"ANSWER: missing phrase {phrase!r}")
    return {"id": item["id"], "target": target, "rank": position,
            "status": "FAIL" if reasons else "PASS", "reasons": reasons}


class InputError(Exception):
    """An input file is missing, unreadable or not in the expected format."""


def read_json(path: Path, what: str):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError as e:
        raise InputError(f"cannot read {what} {path}: {e.strerror or e}")
    except ValueError as e:  # JSONDecodeError and UnicodeDecodeError
        raise InputError(f"{what} {path} is not valid JSON: {e}")


def load_evalset(path: Path) -> list[dict]:
    data = read_json(path, "eval set")
    items = data.get("items") if isinstance(data, dict) else None
    if not isinstance(items, list) or not items:
        raise InputError(f"eval set {path}: expected a JSON object with a non-empty \"items\" list")
    seen = set()
    for n, item in enumerate(items, 1):
        where = f"eval set {path}: item {n}"
        if not isinstance(item, dict):
            raise InputError(f"{where} is not an object")
        for key in ("id", "question", "target"):
            if not isinstance(item.get(key), str) or not item[key].strip():
                raise InputError(f"{where} needs a non-empty string \"{key}\"")
        phrases = item.get("phrases", [])
        if not isinstance(phrases, list) or not all(isinstance(p, str) for p in phrases):
            raise InputError(f"{where} ({item['id']}): \"phrases\" must be a list of strings")
        if item["id"] in seen:
            raise InputError(f"{where}: duplicate id {item['id']!r}")
        seen.add(item["id"])
    return items


def load_previous(path: Path) -> dict:
    data = read_json(path, "--compare file")
    try:
        return {r["id"]: r["status"] for r in data["items"]}
    except (KeyError, TypeError):
        raise InputError(f"--compare file {path} is not output of this script's --json mode")


def main(argv=None) -> int:
    try:
        return run(argv)
    except InputError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2


def run(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--notes-dir", type=Path, default=ROOT / "lessons")
    ap.add_argument("--index", type=Path, default=ROOT / "lessons" / "README.md")
    ap.add_argument("--eval-set", type=Path, default=ROOT / "tools" / "evalset.json")
    ap.add_argument("--top-k", type=int, default=3)
    ap.add_argument("--require-sections", action="store_true",
                    help="require a title and the fixed section headings in every note")
    ap.add_argument("--section", action="append", metavar="HEADING",
                    help="a required heading line (repeatable; implies --require-sections, replaces the default list)")
    ap.add_argument("--json", action="store_true", help="print machine-readable results")
    ap.add_argument("--compare", type=Path, help="earlier --json output; fail on any regression (passed before, fails now)")
    args = ap.parse_args(argv)

    sections = tuple(args.section) if args.section else (SECTIONS if args.require_sections else None)
    items = load_evalset(args.eval_set)
    if not args.notes_dir.is_dir():
        raise InputError(f"notes directory not found: {args.notes_dir}")
    try:
        notes, links, problems = load(args.notes_dir, args.index, sections)
    except (OSError, UnicodeDecodeError) as e:
        raise InputError(f"cannot read notes or index: {e}")
    results = [evaluate(i, notes, links, args.top_k) for i in items]
    failed = [r for r in results if r["status"] == "FAIL"]

    flips = []
    if args.compare:
        before = load_previous(args.compare)
        flips = [r["id"] for r in results if before.get(r["id"]) == "PASS" and r["status"] == "FAIL"]

    if args.json:
        print(json.dumps({"notes": len(notes), "problems": problems, "items": results}, indent=2))
    else:
        print(f"{len(notes)} notes, {len(results)} questions, top-{args.top_k}")
        for r in results:
            print(f"[{r['status']}] {r['id']}  -> {r['target']}  (rank {r['rank']})")
            for reason in r["reasons"]:
                print(f"       {reason}")
        for p in problems:
            print(f"integrity: {p}")
        for f in flips:
            print(f"regression: passed before, fails now: {f}")
        print(f"TOTAL: {len(results) - len(failed)} pass / {len(failed)} fail, "
              f"{len(problems)} integrity problems, {len(flips)} regressions")
    return 1 if failed or problems or flips else 0


if __name__ == "__main__":
    sys.exit(main())
