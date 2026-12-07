#!/usr/bin/env python3
"""Convert a Verbatim speech doc (.docx) to Markdown that keeps card formatting.

  Heading 1-4 (Pocket/Hat/Block/Tag) -> #, ##, ###, ####
  bold -> **x**, underline -> <u>x</u>, highlight -> ==x==

Tolerates the invalid control characters some caselist files contain.
Usage: docx2md.py in.docx [out.md]
"""
import re, sys, zipfile
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
BAD = re.compile(rb"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def load(path, name):
    with zipfile.ZipFile(path) as z:
        try:
            return ET.fromstring(BAD.sub(b"", z.read(name)))
        except KeyError:
            return None


def style_map(path):
    m = {}
    st = load(path, "word/styles.xml")
    if st is None:
        return m
    for s in st.iter(W + "style"):
        sid = s.get(W + "styleId")
        n = s.find(W + "name")
        m[sid] = (n.get(W + "val") if n is not None else sid) or sid
    return m


def on(rpr, tag):
    if rpr is None:
        return False
    e = rpr.find(W + tag)
    if e is None:
        return False
    v = e.get(W + "val")
    return v not in ("0", "false", "none")


def char_style_flags(path):
    """Verbatim uses character styles (Emphasis, Style Underline, Cite...)."""
    flags = {}
    st = load(path, "word/styles.xml")
    if st is None:
        return flags
    for s in st.iter(W + "style"):
        if s.get(W + "type") != "character":
            continue
        rpr = s.find(W + "rPr")
        flags[s.get(W + "styleId")] = (on(rpr, "b"), on(rpr, "u"))
    return flags


def convert(path):
    doc = load(path, "word/document.xml")
    names = style_map(path)
    cflags = char_style_flags(path)
    out = []
    for p in doc.iter(W + "p"):
        ppr = p.find(W + "pPr")
        sname = ""
        if ppr is not None and ppr.find(W + "pStyle") is not None:
            sid = ppr.find(W + "pStyle").get(W + "val")
            sname = names.get(sid, sid).lower()
        level = 0
        mh = re.search(r"heading\s*(\d)", sname)
        if mh:
            level = int(mh.group(1))
        elif sname in ("pocket", "hat", "block", "tag"):
            level = ["pocket", "hat", "block", "tag"].index(sname) + 1
        parts = []
        for r in p.iter(W + "r"):
            t = "".join((x.text or "") if x.tag == W + "t" else ("\t" if x.tag == W + "tab" else "\n" if x.tag == W + "br" else "")
                        for x in r)
            if not t:
                continue
            rpr = r.find(W + "rPr")
            b, u = on(rpr, "b"), on(rpr, "u")
            hl = rpr is not None and (rpr.find(W + "highlight") is not None
                                       or (rpr.find(W + "shd") is not None and rpr.find(W + "shd").get(W + "fill") not in (None, "auto", "FFFFFF")))
            if rpr is not None and rpr.find(W + "rStyle") is not None:
                cb, cu = cflags.get(rpr.find(W + "rStyle").get(W + "val"), (False, False))
                b, u = b or cb, u or cu
            if level:
                parts.append(t)
                continue
            s = t
            lead = len(s) - len(s.lstrip()); trail = len(s) - len(s.rstrip())
            core = s.strip()
            if core:
                if u: core = f"<u>{core}</u>"
                if b: core = f"**{core}**"
                if hl: core = f"=={core}=="
            parts.append(s[:lead] + core + (s[len(s) - trail:] if trail else ""))
        text = re.sub(r" {2,}", " ", "".join(parts)).strip()
        if not text:
            continue
        out.append(("#" * level + " " + text) if level else text)
    return "\n\n".join(out) + "\n"


if __name__ == "__main__":
    md = convert(sys.argv[1])
    if len(sys.argv) > 2:
        open(sys.argv[2], "w").write(md)
    else:
        sys.stdout.write(md)
