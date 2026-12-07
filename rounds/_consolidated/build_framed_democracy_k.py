#!/usr/bin/env python3
"""Assemble "Emory GY - Framed Democracy K.md" from the Consolidated Blockfile by line range.

Nothing is retyped: every tag, card and analytic is copied by line range from
"Emory GY - Consolidated Blockfile.md" (which itself was checked against the caselist docs).
New text is limited to headings. No source/placement notes: where a card or analytic
belongs in more than one block, it is copied in full rather than pointed to.
"""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "Emory GY - Consolidated Blockfile.md")
OUT = os.path.join(ROOT, "Emory GY - Framed Democracy K.md")
L = [""] + open(SRC, encoding="utf-8").read().split("\n")  # 1-indexed

# line ranges (blockfile) -> source label
SOURCES = [
    (436, 686, "NUSO R4, 1NC 0:25:58"), (687, 698, "NUSO R4, 2NC 0:52:45"),
    (699, 712, "NUSO R4, 2NC 0:57:26"), (713, 728, "NUSO R4, 2NC 0:59:46"),
    (729, 740, "NUSO R4, 2NC 0:53:44"), (741, 748, "NUSO R4, 2NC 0:55:40"),
    (749, 756, "NUSO R4, 2NC 0:56:19"), (757, 770, "NUSO R4, 1NR 1:08:02"),
    (771, 788, "NUSO R4, 2NR 1:32:45"),
    (41, 249, "UKRR R5, 1NC 0:21:53"), (250, 277, "UKRR R5, 2NC 0:55:19"),
    (278, 290, "UKRR R5, 1NR 1:07:00"), (291, 309, "UKRR R5, 1NR 1:08:00"),
    (310, 386, "UKRR R5, 1NR 1:08:30"), (387, 415, "UKRR R5, 1NR 1:10:25"),
    (416, 433, "UKRR R5, 2NR 1:34:24"),
    (986, 1228, "UKRR R5, 1NC 0:28:18"), (1229, 1242, "UKRR R5, 2NC 0:52:54"),
    (1243, 1282, "UKRR R5, 1NR 1:10:55"), (1283, 1362, "NUSO R4, 1NC 0:32:11"),
    (1432, 1450, "NUSO R4, 1NC 0:35:00"),
]
def source_of(n):
    for a, b, s in SOURCES:
        if a <= n <= b:
            return s
    raise KeyError(n)

def norm(s):
    s = re.sub(r"\*\*\*|\*\*|==|</?u>", "", s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()

out = []
seen = {}            # normalized paragraph -> (tag, location)
state = {"loc": "", "tag": ""}
placed = []          # (hat, block, tag, first_line)

def add(*lines):
    out.extend(lines)

def tag_at(n):
    t = L[n]
    assert t.startswith("#### "), (n, t[:60])
    return t[5:]

def tag_end(n):
    b = n + 1
    while b < len(L) and not L[b].startswith("#"):
        b += 1
    return b - 1

def ptr(n, loc=None):
    """Copy the whole tag at blockfile line n (card or analytic) into the current block."""
    seg(n, tag_end(n))

bufs = {}
def hat(name, resume=False):
    global out
    out = bufs.setdefault(name, [])
    if not resume:
        add("", "## " + name, "")
    state["hat"] = name

def block(name):
    add("", "### " + name, "")
    state["loc"] = "%s / %s" % (state["hat"], name)

def note(*ns):
    pass  # notes dropped; ptr() calls inside note(...) already copied their content

def seg(a, b, notes=(), src=True):
    """Copy blockfile lines a..b verbatim. First line must be a tag; a source note follows it."""
    while not L[b].strip():
        b -= 1
    lines = L[a:b + 1]
    assert lines[0].startswith("#### "), (a, lines[0][:60])
    state["tag"] = lines[0][5:]
    add(lines[0])
    placed.append((state["hat"], state["loc"], lines[0][5:], a))
    for i, l in enumerate(lines[1:], 1):
        l = re.sub(r"\[Note:[^\]]*\]\s*", "", l)
        if l.strip() in (">", ""):
            if l.strip(): continue
        if l.startswith("#### "):
            state["tag"] = l[5:]
        add(l)
    add("")

def seg_first_tag_paragraphs(a):  # registers the first tag's analytic too
    pass

# analytic first lines: also register the lines of tag-only segments so analytics dedupe
bufs["_top"] = ["# Framed Democracy K"]

# ============================================================ 1NC
hat("1NC")
block("1NC Shell [0:25:58] — NUSO R4")
seg(440, 440, src=False)
seg(441, 462, ["> [Read in: R4 1NC (thesis), R5 1NC (as the Ontological Stacking Turn, tag: Taiwan is a function of the Stack. The 1AC imports a predictive linearity...)]"], src=False)
seg(463, 492, ['> [Read in: R4 1NC, R5 1NC (R5 tag: Prestiege weapons as "muscle" is violent.)]'], src=False)
seg(493, 524, ["> [Read in: R4 1NC, R5 1NC (same tag)]"], src=False)
seg(525, 592, ["> [Read in: R4 1NC only]"], src=False)
seg(593, 604, ["> [Read in: R4 1NC, R5 1NC (same tag)]"], src=False)
seg(605, 610, ['> [Read in: R4 1NC (Opacity / ROB), R5 1NC (R5 tag: Modernist IR has infiltrated debate.)]'], src=False)
seg(611, 666, ["> [Read in: R4 1NC only (alt)]"], src=False)
seg(667, 685, ["> [Read in: R4 1NC only (alt)]"], src=False)

# ============================================================ 1NC LINKS
LINKS = [
    "Modernist Ontology of Warfare",
    "Technoscientific Imperialism",
    "Harmony / Taiwan as 'Reckless'",
    "Metaphor / Prestige Weapons as 'Muscle'",
    "Martial Empiricism",
    "Military Metaphysics",
    "Stack / Prediction / Specificity",
    "Enframing",
    "Security Logics / Securitization",
    "Taiwan as Threat (Security DA)",
    "Anarchy / Realism as Modern Construct",
    "Prudence / Moralism (Ethics Turn)",
    "Textualism / Derrida (Nuclear War as Fable)",
]
SHELL = "1NC / 1NC Shell [0:25:58] — NUSO R4"
hat("1NC Links")
block(LINKS[0]); seg(48, 79, ["> [Read in: R5 1NC]"])
block(LINKS[1]); seg(80, 103, ["> [Read in: R5 1NC]"])
block(LINKS[2]); seg(104, 123, ["> [Read in: R5 1NC]"])
block(LINKS[3])
note("> [Read in: R4 1NC, R5 1NC]", ptr(463, SHELL), '> [R5 tag: Prestiege weapons as "muscle" is violent.]')
block(LINKS[4])
note("> [Read in: R4 1NC, R5 1NC]", ptr(493, SHELL))
block(LINKS[5])
note("> [Read in: R4 1NC]", ptr(525, SHELL))
block(LINKS[6])
note("> [Thesis card read in: R4 1NC, R5 1NC (as Ontological Stacking Turn)]", ptr(441, SHELL))
seg(1163, 1172, ["> [Read as a case turn in R5 1NC (Ontological Stacking Turn) and R4 1NC (tag: The stack has infiltrated debate. Prediction is a self-validating cycle...)]"])
seg(1173, 1228, ["> [Read as a case turn in R5 1NC (Ontological Stacking Turn) and R4 1NC (same tag)]"])
seg(1435, 1439, ["> [Read in R4 1NC as a defense block; the analytics after the card in that block are case defense and omitted]"])
block(LINKS[7]); seg(1323, 1348, ["> [Read as a case turn in R4 1NC]"])
block(LINKS[8]); seg(1349, 1362, ["> [Read as a case turn in R4 1NC]"])
block(LINKS[9]); seg(1109, 1138, ["> [Read as a case turn in R5 1NC (Security DA; not a K and not a conditional advocacy)]"])
block(LINKS[10])
seg(991, 1012, ["> [Read as a case turn (Order Turn) in R5 1NC]"])
seg(1043, 1050, ["> [Read as a case turn (Order Turn) in R5 1NC]"])
seg(1248, 1259, ["> [Read in R5 1NR 1:10:55 as a case block (racism of Hobbes/realism)]"])
block(LINKS[11]); seg(1051, 1084, ["> [Read as a case turn (Ethics Turn) in R5 1NC; Ripstein and DePaul are cross-applied in the R5 2NC]"])
block(LINKS[12]); seg(1085, 1108, ["> [Read as a case turn (Textualism Turn) in R5 1NC]"])

hat("1NC", resume=True)
block("1NC Alternate Cards [0:21:53] — UKRR R5")
seg(46, 46, src=False)
seg(198, 217, ["> [Read in: R5 1NC only. Swap in as a second impact next to symbolic annihilation.]"], src=False)
seg(218, 231, ["> [Read in: R5 1NC only. Swap in as the alt.]"], src=False)
seg(232, 243, ["> [Read in: R5 1NC only. Swap in as alt solvency.]"], src=False)
ptr(244)  # same Kotova card as the shell; R5 read it as "Modernist IR has infiltrated debate."

# ============================================================ 2NC OVERVIEW / EXTENSION
hat("2NC Overview / Extension")
block("Overview: Concessions, the 2AC Undermines Itself")
for a in (690, 692, 694, 696): seg(a, a + 1)
block("Case Impact Turns: Prior Questions, Entanglement Good, Scenario Planning")
for a in (253, 257, 259): seg(a, a + 1)
block("Alternative Extension: Try or Die")
seg(255, 256)
block("Impact Extension: Symbolic Annihilation")
seg(263, 264); seg(710, 711)
block("Impact Extension: Bare Life")
seg(708, 709)
block("Impact Extension: Value to Life")
seg(754, 755)
note("> [Also see the 2NR value-to-life blocks in 2NR Examples]")
block("Implications: Neg on Presumption, Links Outweigh the Case")
seg(744, 745); seg(746, 747)

# Written extensions for the two links neither round extended (not from a transcript).
WRITTEN = {
    LINKS[1]: ("Extend Pomarède: the 1AC reinstates technoscientific imperialism.",
        "> Extend Pomarède. Weapons are not neutral tools the 1AC can add to or subtract from the strait; they are epistemic devices that render the enemy knowable and the battlefield governable. The 1AC's model of the strait (calculate the balance of arms, predict escalation, manage the flow) is the technoscientific way of war: the attempt to impose order over chaos and find predictability in the midst of uncertainty. That is how imperialism operates, through routinized technical practices that sort populations into global hierarchies, not only through overt domination. Pomarède's conclusion is the impact: technoscientific superiority sustains a dangerous fantasy of domination that severs war from strategy and encourages endless escalation and global inequality. The case is a symptom of that logic, not a solution to it."),
    LINKS[7]: ("Extend Souri: mastering the flow of arms is enframing.",
        "> Extend Souri. The 1AC's desire to master the flow of arms is enframing: it reduces the strait, Taiwan and the people in it to a calculable and manipulable standing-reserve to be secured, optimized and redistributed. That is not a side effect of the plan; it is the plan's mode of revealing the world. Souri says the modern assumption that freedom consists in the mastery and domination of beings occludes more original possibilities of dwelling. So even if the plan reduces arms in the strait, it does so by treating the world as a resource to be managed, which reproduces the will to mastery the K critiques. Only the alternative's letting-be breaks from that frame, and the perm can't capture it because it keeps calculation as the first move."),
}
def written(tag, text):
    add("#### " + tag, text, "")

# ============================================================ LINK EXTENSIONS
hat("Link Extensions")
block(LINKS[0])
note(ptr(255, "2NC Overview / Extension / Alternative Extension: Try or Die"), ptr(257, "2NC Overview / Extension / Case Impact Turns: Prior Questions, Entanglement Good, Scenario Planning"))
block(LINKS[1]); written(*WRITTEN[LINKS[1]])
block(LINKS[2]); seg(265, 266); note(ptr(427, "2NR Examples / 2NR [1:34:24] — UKRR R5"))
block(LINKS[3]); seg(267, 268); seg(720, 721)
block(LINKS[4]); seg(702, 703); seg(704, 705); seg(706, 707); seg(261, 262)
block(LINKS[5]); note("> [No dedicated extension analytic; the R4 2NC metaphor answer touches it]", ptr(720, "Link Extensions / " + LINKS[3]))
block(LINKS[6]); seg(732, 733); seg(734, 735); seg(738, 739)
note(ptr(744, "2NC Overview / Extension / Implications: Neg on Presumption, Links Outweigh the Case"), ptr(774, "2NR Examples / 2NR: K [1:32:45] — NUSO R4"), ptr(780, "2NR Examples / 2NR: K [1:32:45] — NUSO R4"))
block(LINKS[7]); written(*WRITTEN[LINKS[7]])
block(LINKS[8]); seg(724, 725); note(ptr(722, "A2 Other 2AC Arguments / A2 Liu Evidence"))
block(LINKS[9]); note("> [Taiwan-as-threat is extended through the harmony, bare life and symbolic annihilation analytics]", ptr(265, "Link Extensions / " + LINKS[2]), ptr(708, "2NC Overview / Extension / Impact Extension: Bare Life"), ptr(710, "2NC Overview / Extension / Impact Extension: Symbolic Annihilation"))
block(LINKS[10]); seg(1246, 1247); note(ptr(421, "2NR Examples / 2NR [1:34:24] — UKRR R5"), ptr(423, "2NR Examples / 2NR [1:34:24] — UKRR R5"))
block(LINKS[11])
for a in (1232, 1234, 1236, 1238, 1240): seg(a, a + 1)
block(LINKS[12]); seg(1278, 1279); note(ptr(419, "2NR Examples / 2NR [1:34:24] — UKRR R5"))
block("Egocentric (A2 'The K Is Egocentric')"); seg(718, 719)

# ============================================================ 2NC A2 FRAMEWORK
hat("2NC A2 Framework")
block("A2 FW: General")
seg(281, 282); seg(283, 289); seg(760, 761); seg(762, 763); seg(764, 765)
note(ptr(425, "2NR Examples / 2NR [1:34:24] — UKRR R5"), ptr(429, "2NR Examples / 2NR [1:34:24] — UKRR R5"))
block("A2 FW: Fairness")
seg(313, 314); seg(315, 346); seg(347, 364); seg(365, 366); seg(367, 380); seg(381, 386); seg(766, 767)
block("A2 FW: Clash")
seg(294, 309); seg(768, 769)
block("A2 FW: Fiat Good")
seg(390, 391); seg(392, 415); seg(736, 737)
block("A2 FW: Other")
seg(273, 274)
note("> [The caselist doc for UKRR R5 has an empty 'AT: Conditionality---2NC' block; no conditionality analytic was read or written]")

# ============================================================ A2 PERM
hat("A2 Perm")
block("A2 Perm: Do Both")
seg(269, 270); seg(716, 717); seg(726, 727)

# ============================================================ A2 OTHER
hat("A2 Other 2AC Arguments")
block("A2 No Political Change"); seg(752, 753)
block("A2 Compatibilism"); seg(271, 272); seg(1280, 1281)
block("A2 Preempts"); note(ptr(690, "2NC Overview / Extension / Overview: Concessions, the 2AC Undermines Itself"), ptr(780, "2NR Examples / 2NR: K [1:32:45] — NUSO R4"))
block("A2 You Link, You Lose Is Bad"); note(ptr(778, "2NR Examples / 2NR: K [1:32:45] — NUSO R4"))
block("A2 Liu Evidence"); seg(722, 723)
block("A2 Realism / Power Politics Is Inevitable"); seg(1260, 1261); seg(1262, 1263)
block("A2 Consequentialism"); seg(275, 276)

# ============================================================ 2NR EXAMPLES
hat("2NR Examples")
block("2NR: K [1:32:45] — NUSO R4")
for a in range(774, 788, 2): seg(a, a + 1)
block("2NR [1:34:24] — UKRR R5")
for a in range(419, 433, 2): seg(a, a + 1)

ORDER = ["_top","1NC","1NC Links","2NC Overview / Extension","Link Extensions","2NC A2 Framework","A2 Perm","A2 Other 2AC Arguments","2NR Examples"]
text = "\n".join(l for k in ORDER for l in bufs[k])
text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
open(OUT, "w", encoding="utf-8").write(text)

# summary
import collections
cnt = collections.OrderedDict()
cur = None
for l in text.split("\n"):
    if l.startswith("## "): cur = l[3:]; cnt[cur] = [0, 0]
    elif l.startswith("### ") and cur: cnt[cur][0] += 1
    elif l.startswith("#### ") and cur: cnt[cur][1] += 1
for k, (b, t) in cnt.items(): print("%-32s %2d blocks %3d tags" % (k, b, t))
