#!/usr/bin/env python3
"""Assemble "Emory GY - Consolidated Blockfile.md" from the per-round blockfiles.

Re-run:  python3 rounds/_consolidated/build_emory_consolidated.py
To add a round: add it to ROUNDS, then add B(...) entries to the OUTLINE below.
Everything is copied by line slice from the per-round files; the only text this
script writes is pocket/hat/block headings, the `> [Source: ...]` line, the
`> [Also covers: ...]` pointer lines and the `> [Same card as above: ...]` markers.
"""
import glob, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "Emory GY - Consolidated Blockfile.md")

# key -> (folder under rounds/, display name, predicate for "Emory's pockets")
ROUNDS = {
    "R5":  ("ukrr-r5-dartmouth-cg-v-emory-gy",      "UKRR R5",      lambda p: p.startswith("Emory GY Neg")),
    "R4":  ("nuso-r4-kansas-ou-v-emory-gy",         "NUSO R4",      lambda p: "Emory GY" in p and not p.startswith("CX")),  # speech-ordered blockfile
    "R6":  ("ukrr-r6-emory-gy-v-msu-lm",            "UKRR R6",      lambda p: p.startswith("Emory GY Aff") or p == "Aff Later Speeches"),
    "R1":  ("nuso-r1-emory-gy-v-mostate-cn",        "NUSO R1",      lambda p: p.startswith("Emory GY Aff")),
    "R3":  ("nuso-r3-emory-gy-v-michigan-ac",       "NUSO R3",      lambda p: p.startswith("Emory GY Aff")),
    "U3":  ("ukrr-r3-emory-gy-v-michigan-bs",       "UKRR R3",      lambda p: p.startswith("Emory GY Aff")),
    "FIN": ("nuso-finals-emory-gy-v-michigan-bs",   "NUSO Finals",  lambda p: p.startswith("Emory GY Aff")),
}

def B(rnd, ts):                 return ("B", rnd, ts)
def ALSO(rnd, ts, covers, hat): return ("ALSO", rnd, ts, covers, hat)
def EXTRA(rnd, ts, base_rnd, base_ts): return ("EXTRA", rnd, ts, base_rnd, base_ts)

# ---------------------------------------------------------------- OUTLINE
H_FW = "A2 T-Framework"
H_CASE = "A2 Presumption and Case Defense"
H_DA = "A2 DIB DA, Assurances DA, Anti-Statism DA"
H_PIK = "A2 PIKs and PICs (Ukraine, Ableism, Epoche, Citation CP, Empire)"
H_OK = "A2 Other Ks (Post-Truth, Impossibility, Exorcism, Nigerian Spectrality, Universality, Ruptural Politics)"
H_THEORY = "A2 Theory (Hypotesting, Conditionality)"

OUTLINE = [
 ("Emory Neg", [
  ("Pluriverse K (vs Taiwan, UKRR R5)", [
    B("R5","0:21:53"),                       # 1NC shell
    B("R5","0:55:19"),                       # 2NC case turns into K, impact turns
    B("R5","1:07:00"),                       # 1NR framework / turning DA
    B("R5","1:08:00"),                       # A2 clash
    B("R5","1:08:30"),                       # A2 fairness
    B("R5","1:10:25"),                       # A2 fiat good
    B("R5","1:34:24"),                       # 2NR
  ]),
  ("Framed Democracy K (vs Taiwan, NUSO R4)", [
    B("R4","0:25:58"),                       # 1NC shell
    B("R4","0:52:45"),                       # 2NC overview
    B("R4","0:57:26"),                       # links
    B("R4","0:59:46"),                       # A2 perm etc
    B("R4","0:53:44"),                       # cybernetics / Joseph dropped
    B("R4","0:55:40"),                       # implications
    B("R4","0:56:19"),                       # A2 no political change
    B("R4","1:08:02"),                       # 1NR K framework
    B("R4","1:32:45"),                       # 2NR
  ]),
  ("T-Reduce (Phenomenological Reduction)", [
    B("R5","0:26:34"),                       # 1NC shell R5
    B("R4","0:31:11"),                       # 1NC shell R4
    B("R4","1:05:48"),                       # 1NR
    B("R4","1:30:24"),                       # 2NR
  ]),
  ("Hegel CP (vs Taiwan, UKRR R5)", [
    B("R5","0:27:15"),                       # 1NC shell
    B("R5","1:09:20"),                       # 1NR net benefit and durability
  ]),
  ("Case Turns and Case Defense vs Taiwan", [
    B("R5","0:28:18"),                       # 1NC case turns
    B("R5","0:52:54"),                       # 2NC moralism good turn
    B("R5","1:10:55"),                       # 1NR anarchy turn, racism of Hobbes
    B("R4","0:32:11"),                       # case turns
    B("R4","0:34:00"),                       # Cato indicts
    B("R4","0:35:00"),                       # defense
  ]),
 ]),
 ("Emory Aff: 1ACs", [
  ("Ghosts 1AC (UKRR R6 version, latest)", [
    B("R6","0:02:17"),
    EXTRA("R3","0:26:39","R6","0:02:17"),    # R3 cards R6 lacks
  ]),
  ("Bataille 1AC (UKRR R3)", [
    B("U3","0:00:22"),
    B("U3","0:08:09"),
  ]),
  ("The Jar 1AC (NUSO Finals)", [
    B("FIN","0:06:50"),
  ]),
 ]),
 ("Emory Aff: Answers (A2)", [
  (H_FW, [
    # --- counter-interp / we meet / definitions / impacts / offense
    B("R1","0:41:30"),
    B("R3","0:58:51"), B("R3","0:59:06"), B("R3","0:59:45"), B("R3","1:00:21"),
    B("U3","0:27:44"),
    B("FIN","0:40:33"), B("FIN","0:41:15"),
    B("R6","0:36:05"), B("R6","0:40:35"),
    ALSO("R3","2:07:13","Topicality, the Pick, empire pick-out answers", H_PIK),
    # --- A2 fairness
    B("R3","1:01:42"), B("U3","0:31:09"), B("FIN","0:42:36"), B("R6","0:39:26"),
    # --- A2 clash
    B("R3","1:02:16"), B("U3","0:32:04"), B("FIN","0:43:36"), B("R6","0:40:12"),
    # --- 1AR extensions
    B("R1","1:21:32"), B("R3","1:38:50"), B("U3","1:11:16"), B("U3","1:12:45"),
    B("FIN","1:17:40"), B("FIN","1:19:44"), B("FIN","1:20:32"), B("FIN","1:21:36"), B("FIN","1:23:00"),
    B("R6","1:11:46"),
    # --- 2AR
    B("R1","1:46:54"),
    B("U3","1:38:08"), B("U3","1:40:34"), B("U3","1:42:13"),
    B("FIN","1:48:03"), B("FIN","1:49:39"), B("FIN","1:50:38"), B("FIN","1:51:39"), B("FIN","1:52:26"),
    B("R6","1:39:03"),
  ]),
  ("A2 Cap K and Marxism K", [
    B("R1","0:40:10"), B("R1","1:18:31"),
    B("U3","0:26:14"), B("U3","1:10:01"),
    B("FIN","0:39:07"),
  ]),
  (H_DA, [
    B("R1","0:38:10"), B("R1","0:38:55"),
    B("R3","0:58:35"), B("R3","1:38:38"),
    B("U3","0:27:30"),
    B("FIN","0:40:24"),
    ALSO("R1","1:46:54","Assurances DA link answer (\"T is distinct from saying no link to assurances\")", H_FW),
  ]),
  (H_PIK, [
    B("R6","0:34:40"), B("R6","0:35:00"),
    B("R3","0:56:15"), B("R3","1:38:06"), B("R3","2:05:33"),
    B("R1","0:39:20"), B("R1","1:21:19"),
    B("R3","2:07:13"),
  ]),
  (H_OK, [
    B("R6","0:35:50"),
    ALSO("R6","0:35:00","Impossibility (permutation, do the alternative)", H_PIK),
    ALSO("R6","0:32:01","A2 Exorcism Fails", H_CASE),
    ALSO("R6","1:11:46","Post-Truth / Robb Impossibility answers in the 1AR", H_FW),
    B("R3","0:56:40"), B("R3","1:37:39"), B("R3","2:06:50"),
    B("R3","0:57:03"),
    B("R3","0:58:01"), B("R3","1:37:11"),
    B("FIN","0:38:06"),
  ]),
  (H_CASE, [
    # presumption
    B("R1","0:37:38"),
    B("R3","0:54:16"), B("R3","0:54:38"),
    B("U3","0:24:50"),
    B("FIN","0:36:17"), B("FIN","1:18:21"),
    # case defense / case overviews
    B("R6","0:32:01"), B("R6","0:32:40"), B("R6","0:33:20"), B("R6","0:34:08"),
    B("R1","0:36:12"), B("R1","0:36:42"), B("R1","1:19:05"), B("R1","1:20:29"),
    B("R3","0:52:49"), B("R3","0:53:52"), B("R3","0:55:11"), B("R3","0:55:37"), B("R3","0:55:50"),
    B("R3","1:35:53"), B("R3","2:02:50"), B("R3","2:04:11"),
    B("U3","0:24:30"), B("U3","0:25:10"), B("U3","0:32:44"), B("U3","1:08:59"),
    B("FIN","0:35:31"), B("FIN","0:36:52"), B("FIN","1:19:05"),
    ALSO("R6","1:11:46","1AR case answers (future generations, Sabsay, deferral, Robb, ghosts offense)", H_FW),
    ALSO("R6","1:39:03","2AR calculation good / promise-breaking / case-page strategy", H_FW),
    ALSO("R1","1:46:54","2AR language syllogism, voting aff is racist, solvency ballots", H_FW),
    ALSO("FIN","1:48:03","2AR presumption flips aff, try or die aff", H_FW),
  ]),
  (H_THEORY, [
    B("R1","0:44:48"),
    ALSO("R6","0:40:35","Conditionality bad (analytic at the end of the block)", H_FW),
  ]),
 ]),
]

# ---------------------------------------------------------------- parsing
HEAD = re.compile(r"#{1,3} ")
SPEECH = re.compile(r"^(1AC|2AC|1AR|2AR|1NC|2NC|1NR|2NR)\b")
TS = re.compile(r"\[(\d:\d\d:\d\d)\]\s*$")

def norm(s):
    s = re.sub(r"\*\*\*|\*\*|==|</?u>", "", s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()

_cache = {}
def blocks(rnd):
    """Emory's ### blocks of one round: list of dicts."""
    if rnd in _cache: return _cache[rnd]
    folder, name, is_emory = ROUNDS[rnd]
    path = glob.glob(os.path.join(ROOT, "rounds", folder, "*Blockfile.md"))[0]
    L = open(path, encoding="utf-8").read().split("\n")
    out = []; pocket = hat = None; cur = None
    for i, l in enumerate(L):
        if HEAD.match(l):
            if cur: cur["end"] = i; out.append(cur); cur = None
            if l.startswith("# "): pocket, hat = l[2:], None
            elif l.startswith("## "): hat = l[3:]
            else:
                m = TS.search(l)
                if is_emory(pocket or ""):
                    cur = dict(title=l[4:], ts=m.group(1) if m else None, hat=hat, pocket=pocket, start=i)
    if cur: cur["end"] = len(L); out.append(cur)
    for b in out:
        body = L[b["start"] + 1:b["end"]]
        while body and not body[-1].strip(): body.pop()
        b["body"] = body
        sm = SPEECH.match(b["title"]) or SPEECH.match(b["hat"] or "")
        b["speech"] = sm.group(1) if sm else (b["hat"] or "")
    _cache[rnd] = out
    return out

def find(rnd, ts):
    hit = [b for b in blocks(rnd) if b["ts"] == ts]
    if len(hit) != 1:
        sys.exit(f"outline error: {rnd} {ts} matched {len(hit)} Emory blocks")
    return hit[0]

def src_line(rnd, b):
    return f"> [Source: {ROUNDS[rnd][1]}, {b['speech']} {b['ts']}]"

def heading(rnd, b):
    return f"### {b['title']} — {ROUNDS[rnd][1]}"

# ---------------------------------------------------------------- 1AC extras
def units(body):
    """Split a 1AC body into units: run of #### tag lines + the body that follows."""
    segs = []; cur = None
    for l in body:
        if l.startswith("#### "):
            if cur and not any(x.strip() for x in cur["body"]): cur["tags"].append(l)
            else: cur = {"tags": [l], "body": []}; segs.append(cur)
        elif cur is not None: cur["body"].append(l)
    return segs

def ukey(u): return norm(" ".join(x for x in u["body"] if x.strip()))

def extra_lines(rnd, ts, base_rnd, base_ts):
    base = {ukey(u) for u in units(find(base_rnd, base_ts)["body"])}
    out = []
    for u in units(find(rnd, ts)["body"]):
        if ukey(u) not in base:
            out += u["tags"] + u["body"]
    while out and not out[-1].strip(): out.pop()
    return out

# ---------------------------------------------------------------- dedupe (per hat)
def dedupe(body, seen):
    """Replace a repeat of an identical card body with a pointer to the first copy."""
    out = []; i = 0; n = len(body)
    while i < n:
        if not body[i].startswith("#### "):
            out.append(body[i]); i += 1; continue
        # a run of consecutive tag lines
        j = i; tags = []
        while j < n and body[j].startswith("#### "):
            if body[j].startswith("#### "): tags.append(body[j])
            j += 1
        out.extend(body[i:j])
        k = j
        while k < n and not body[k].startswith("#### "): k += 1
        seg = body[j:k]
        text = [x for x in seg if x.strip() and not x.startswith("> ")]
        key = norm(" ".join(text))
        if len(key.split()) >= 40:
            tag = tags[-1][5:] if tags else ""
            if key in seen:
                new = []; placed = False
                for x in seg:
                    if x.strip() and not x.startswith("> "):
                        if not placed: new.append(f"> [Same card as above: {seen[key]}]"); placed = True
                    else: new.append(x)
                seg = new
            else:
                seen[key] = tag
        out.extend(seg); i = k
    return out

# ---------------------------------------------------------------- assemble
def build():
    out = []; index = []; used = set(); n_cards_deduped = 0
    for pocket, hats in OUTLINE:
        out += [f"# {pocket}", ""]
        index.append((pocket + ":", None))
        for hat, entries in hats:
            out += [f"## {hat}", ""]
            seen = {}; real = 0; ptr = 0; rounds = []
            for e in entries:
                kind, rnd, ts = e[0], e[1], e[2]
                b = find(rnd, ts)
                if ROUNDS[rnd][1] not in rounds: rounds.append(ROUNDS[rnd][1])
                if kind == "B":
                    used.add((rnd, ts)); real += 1
                    out += [heading(rnd, b), src_line(rnd, b), ""] + dedupe(b["body"], seen) + [""]
                elif kind == "EXTRA":
                    body = extra_lines(rnd, ts, e[3], e[4])
                    if not body: continue
                    used.add((rnd, ts)); real += 1
                    out += [f"### Additional 1AC cards (from {ROUNDS[rnd][1]})", src_line(rnd, b), ""] + dedupe(body, seen) + [""]
                else:
                    covers, main = e[3], e[4]
                    ptr += 1
                    out += [heading(rnd, b), src_line(rnd, b), f"> [Also covers: {covers}. Full block is under \"## {main}\".]", ""]
            index.append((hat, (real, ptr, rounds)))
    # everything Emory said must be placed somewhere
    missing = []
    for rnd in ROUNDS:
        for b in blocks(rnd):
            if (rnd, b["ts"]) not in used and b["body"]:
                # R1's 1AC is a stub with no cards; an Emory block must otherwise be placed
                missing.append((ROUNDS[rnd][1], b["title"], len([x for x in b["body"] if x.strip()])))
    head = ["# Index", ""]
    for hat, v in index:
        if v is None: head += [f"{hat}", ""]; continue
        real, ptr, rounds = v
        head += [f"{hat}: {real} block{'' if real == 1 else 's'}" + (f" (+{ptr} pointer{'' if ptr == 1 else 's'})" if ptr else "") + f" | {', '.join(rounds)}", ""]
    return "\n".join(head + out).rstrip() + "\n", missing

if __name__ == "__main__":
    text, missing = build()
    open(OUT, "w", encoding="utf-8").write(text)
    print("wrote", OUT, len(text.split("\n")), "lines")
    for m in missing: print("NOT PLACED:", m)
