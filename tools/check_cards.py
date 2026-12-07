#!/usr/bin/env python3
"""Check that every card body in a blockfile is copied from a caselist doc.

A "card body" is any non-heading, non-analytic ("> ") paragraph of 40+ words.
Each must appear (formatting and whitespace stripped) inside one of the caselist .md files.
Usage: check_cards.py blockfile.md caselist_dir [more_dirs...]
Exit 1 if any card body isn't found.
"""
import glob, os, re, sys

def norm(s):
    s = re.sub(r"\*\*\*|\*\*|==|</?u>", "", s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()

src = ""
for d in sys.argv[2:]:
    for f in glob.glob(os.path.join(d, "**", "*.md"), recursive=True):
        src += "\n" + norm(open(f, encoding="utf-8").read())
bad = 0; n = 0
for i, line in enumerate(open(sys.argv[1], encoding="utf-8"), 1):
    t = line.strip()
    if not t or t.startswith(("#", "> ", "---")) or len(t.split()) < 40:
        continue
    n += 1
    if norm(t) not in src:
        bad += 1
        print(f"NOT FOUND line {i}: {t[:120]}...")
print(f"{n} card bodies checked, {bad} not found in caselist")
sys.exit(1 if bad else 0)
