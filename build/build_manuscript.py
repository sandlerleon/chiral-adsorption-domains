# -*- coding: utf-8 -*-
"""Build the J. Chem. Phys. manuscript (AIP style) from content.py.

    python build_manuscript.py <figdir> <out.docx>

AIP order: title, author, affiliation, abstract, text, supplementary material, acknowledgments, author declarations,
data availability, references. Citations are numbered by first appearance and set as superscripts.
"""
import re
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor

import content as C

FIGDIR, OUT = sys.argv[1], sys.argv[2]
FONT = "Times New Roman"
TOK = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|_\{[^}]*\}|\^\{[^}]*\}|\[@[^\]]+\])")

# ---------------------------------------------------------------- citation numbering in order of first appearance
order = []


def scan(text):
    for m in re.finditer(r"\[@([^\]]+)\]", text):
        for k in m.group(1).split(","):
            k = k.strip()
            if k not in C.REFS:
                raise KeyError("unknown reference key " + k)
            if k not in order:
                order.append(k)


for b in C.B:
    if b[0] in ("p", "h1", "h2", "eq"):
        scan(b[1])
    elif b[0] == "fig":
        scan(b[2])
    elif b[0] == "table":
        scan(b[1])
        for row in b[3]:
            for cell in row:
                scan(cell)
unused = [k for k in C.REFS if k not in order]
if unused:
    raise SystemExit("references never cited: %s" % unused)
NUM = {k: i + 1 for i, k in enumerate(order)}


def cite(keys):
    n = sorted(NUM[k.strip()] for k in keys.split(","))
    out, i = [], 0
    while i < len(n):
        j = i
        while j + 1 < len(n) and n[j + 1] == n[j] + 1:
            j += 1
        out.append(str(n[i]) if j == i else ("%d,%d" % (n[i], n[j]) if j == i + 1 else "%d–%d" % (n[i], n[j])))
        i = j + 1
    return ",".join(out)


# ---------------------------------------------------------------- document setup (US Letter, 1.5 spacing, line numbers)
doc = Document()
st = doc.styles["Normal"]
st.font.name = FONT
st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
st.paragraph_format.line_spacing = 1.5
st.paragraph_format.space_after = Pt(6)
for name, size in (("Heading 1", 12), ("Heading 2", 12), ("Title", 15)):
    s = doc.styles[name]
    s.font.name = FONT
    s.font.size = Pt(size)
    s.font.bold = True
    s.font.italic = False
    s.font.color.rgb = RGBColor(0, 0, 0)
    rpr = s.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), FONT)
    s.paragraph_format.space_before = Pt(12 if name != "Title" else 0)
    s.paragraph_format.space_after = Pt(6)
    s.paragraph_format.keep_with_next = True

sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Inches(1))
ln = OxmlElement("w:lnNumType")
ln.set(qn("w:countBy"), "1")
ln.set(qn("w:restart"), "continuous")
ln.set(qn("w:distance"), "283")
sec._sectPr.append(ln)
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for t, txt in (("begin", None), (None, "PAGE"), ("end", None)):
    r = fp.add_run()
    if t:
        el = OxmlElement("w:fldChar")
        el.set(qn("w:fldCharType"), t)
    else:
        el = OxmlElement("w:instrText")
        el.set(qn("xml:space"), "preserve")
        el.text = txt
    r._r.append(el)


def no_line_numbers(p):
    ppr = p._p.get_or_add_pPr()
    el = OxmlElement("w:suppressLineNumbers")
    ppr.append(el)


def runs(par, text, size=None, bold=False, italic=False):
    text = C.resolve(text)
    for tok in TOK.split(text):
        if not tok:
            continue
        sub = sup = it = bd = False
        if tok.startswith("[@"):
            tok, sup = cite(tok[2:-1]), True
        elif tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            tok, bd = tok[2:-2], True
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            tok, it = tok[1:-1], True
        elif tok.startswith("_{"):
            tok, sub = tok[2:-1].replace("*", ""), True
        elif tok.startswith("^{"):
            tok, sup = tok[2:-1].replace("*", ""), True
        r = par.add_run(tok)
        r.font.name = FONT
        r.bold = bold or bd
        r.italic = italic or it
        if size:
            r.font.size = Pt(size)
        if sub:
            r.font.subscript = True
        if sup:
            r.font.superscript = True
    return par


def para(text, align=None, size=None, bold=False, italic=False, after=None):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    runs(p, text, size=size, bold=bold, italic=italic)
    return p


def heading(text, level):
    h = doc.add_heading(level=level)
    runs(h, text, size=12, bold=(level == 1), italic=(level == 2))
    return h


def caption(text, size=10.5):
    """'FIG. 1.' or 'TABLE I.' label in bold, rest normal."""
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(10)
    m = re.match(r"^((?:FIG\.|TABLE) [0-9IVX]+\.)\s*(.*)$", text, re.S)
    runs(p, m.group(1) + " ", size=size, bold=True)
    runs(p, m.group(2), size=size)
    return p


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), hexcolor)
    tcPr.append(sh)


def set_alt(inline_shape, text):
    docpr = inline_shape._inline.docPr
    docpr.set("descr", text)
    docpr.set("title", text[:120])


def table(cap, header, rows, widths, note):
    caption(cap).paragraph_format.keep_with_next = True
    t = doc.add_table(rows=1 + len(rows), cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for r, row in enumerate([header] + rows):
        for c, txt in enumerate(row):
            cell = t.cell(r, c)
            cell.width = Cm(widths[c])
            cp = cell.paragraphs[0]
            cp.paragraph_format.line_spacing = 1.0
            cp.paragraph_format.space_after = Pt(2)
            runs(cp, txt, size=9.5, bold=(r == 0))
            if r == 0:
                shade(cell, "E7E7E7")
    if note:
        para(note, size=9.5, after=10)
    else:
        doc.add_paragraph().paragraph_format.space_after = Pt(4)


# ---------------------------------------------------------------- front matter
para(C.SPECIAL_TOPIC, size=10.5, italic=True, after=6)
tp = doc.add_paragraph(style="Title")
runs(tp, C.TITLE, size=15, bold=True)
para(C.AUTHOR + "^{a)}", size=12, bold=False, after=2, align=WD_ALIGN_PARAGRAPH.LEFT)
para(C.AFFIL, size=11, italic=True, after=2)
para("ORCID: " + C.ORCID, size=11, after=2)
para("^{a)}Author to whom correspondence should be addressed: " + C.EMAIL, size=11, after=12)
heading("ABSTRACT", 1)
para(C.ABSTRACT)
p = doc.add_paragraph()
runs(p, "Keywords: ", bold=True, size=11)
runs(p, C.KEYWORDS, size=11)

fig_no = 0
for b in C.B:
    kind = b[0]
    if kind == "h1":
        heading(b[1], 1)
    elif kind == "h2":
        heading(b[1], 2)
    elif kind == "p":
        para(b[1])
    elif kind == "eq":
        p = doc.add_paragraph()
        p.paragraph_format.tab_stops.add_tab_stop(Inches(3.25), WD_TAB_ALIGNMENT.CENTER)
        p.paragraph_format.tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT)
        p.add_run("\t")
        runs(p, b[1])
        p.add_run("\t(%d)" % C.eqnums()[b[2]]).font.name = FONT
    elif kind == "fig":
        fig_no += 1
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        shp = p.add_run().add_picture(FIGDIR + "/" + b[1], width=Inches(6.5))
        alt = re.sub(r"_\{|\^\{|\}|\*", "", b[2])
        set_alt(shp, alt.split(". ", 2)[-1][:600])
        caption(b[2])
    elif kind == "table":
        table(*b[1:])

heading("SUPPLEMENTARY MATERIAL", 1)
para(C.SUPP)
heading("ACKNOWLEDGMENTS", 1)
para(C.ACK)
heading("AUTHOR DECLARATIONS", 1)
for head, txt in C.DECL:
    heading(head, 2)
    para(txt)
heading("DATA AVAILABILITY", 1)
para(C.DATA.replace("[[REF]]", str(NUM["code2026"])))
heading("REFERENCES", 1)
for k in order:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Inches(0.35)
    p.paragraph_format.first_line_indent = Inches(-0.35)
    runs(p, "^{%d}" % NUM[k], size=11)
    runs(p, C.REFS[k], size=11)

doc.core_properties.author = C.AUTHOR
doc.core_properties.title = C.TITLE
doc.save(OUT)
print("saved", OUT, "| references", len(order), "| figures", fig_no)
