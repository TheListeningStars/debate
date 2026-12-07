#!/usr/bin/env python3
"""Build a Verbatim-styled .docx from blockfile Markdown.

Markdown conventions (the same ones docx2md.py writes, so cards copy across as-is):
  # Pocket   ## Hat   ### Block   #### Tag
  **bold**  -> cite style (Style 13 pt Bold)
  <u>x</u>  -> Style Underline
  ==x==     -> turquoise highlight
  ***x***   -> Emphasis (bold underlined, Verbatim's emphasis style)
  Lines starting with "> " -> Analytic paragraph style (for notes/instructions).
  "> [Source: ...]" and "> [See: ...]" notes are dropped from the .docx.
  A line with only "---" is ignored (visual separator in the .md).

Usage: md2docx.py in.md out.docx
"""
import copy, os, re, sys
import docx
from docx.enum.text import WD_COLOR_INDEX

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "verbatim_template.docx")
TOKEN = re.compile(r"(\*\*\*|\*\*|==|<u>|</u>)")


def clear_body(d):
    body = d.element.body
    for el in list(body):
        if not el.tag.endswith("sectPr"):
            body.remove(el)


def add_runs(par, text, styles):
    state = {"b": False, "u": False, "h": False, "e": False}
    for piece in TOKEN.split(text):
        if piece == "***":
            state["e"] = not state["e"]; continue
        if piece == "**":
            state["b"] = not state["b"]; continue
        if piece == "==":
            state["h"] = not state["h"]; continue
        if piece == "<u>":
            state["u"] = True; continue
        if piece == "</u>":
            state["u"] = False; continue
        if not piece:
            continue
        r = par.add_run(piece)
        if state["e"] and "Emphasis" in styles:
            r.style = d_styles["Emphasis"]
        elif state["b"] and "Style 13 pt Bold" in styles:
            r.style = d_styles["Style 13 pt Bold"]
            if state["u"]:
                r.underline = True
        elif state["u"] and "Style Underline" in styles:
            r.style = d_styles["Style Underline"]
        else:
            if state["b"]: r.bold = True
            if state["u"]: r.underline = True
        if state["h"]:
            r.font.highlight_color = WD_COLOR_INDEX.TURQUOISE


def build(md, out):
    global d_styles
    d = docx.Document(TEMPLATE)
    clear_body(d)
    d_styles = d.styles
    names = {s.name for s in d.styles}
    for raw in md.splitlines():
        line = raw.rstrip()
        if not line.strip() or line.strip() == "---":
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", line)
        if m:
            p = d.add_paragraph(style=f"Heading {len(m.group(1))}")
            add_runs(p, m.group(2).replace("**", "").replace("==", "").replace("<u>", "").replace("</u>", ""), set())
        elif line.startswith(("> [Source:", "> [See")):
            continue
        elif line.startswith("> "):
            p = d.add_paragraph(style="Analytic" if "Analytic" in names else "Normal")
            add_runs(p, line[2:], names)
        else:
            p = d.add_paragraph(style="Normal")
            add_runs(p, line, names)
    d.save(out)


if __name__ == "__main__":
    build(open(sys.argv[1], encoding="utf-8").read(), sys.argv[2])
    print("wrote", sys.argv[2])
