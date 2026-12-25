"""Build a phase "problems and fixes" PDF report from a JSON file.

Usage:
    python build_report.py report.json out.pdf
    python build_report.py phase-1.json phase-2.json combined.pdf   # several, one PDF

The JSON shape is documented in references/phase-report.md. Text fields accept a small
subset of Markdown: **bold**, *italic* and `code`. With a "glossary" list, every term in the
text links to its entry on a Terms page at the end, which some PDF readers can preview.
"""

import json
import os
import re
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    CondPageBreak,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ACCENT = colors.HexColor("#E2531F")
TEXT = colors.HexColor("#1F1F1F")
MUTED = colors.HexColor("#6B6B6B")
LABEL = colors.HexColor("#8C8C8C")
LINK = "#B8461B"
PANEL = colors.HexColor("#F2F2F2")

STATUS = {
    "avoided": ("AVOIDED", "#2F7FE0"),
    "decided": ("DECIDED", "#2F7FE0"),
    "accepted": ("ACCEPTED", "#2F7FE0"),
    "fixed": ("FIXED", "#2E9E4F"),
    "explained": ("EXPLAINED", "#7A7A7A"),
    "worked around": ("WORKED AROUND", "#7B4FD8"),
    "open": ("OPEN: YOUR STEP", "#E2531F"),
}

PAGE_W, PAGE_H = A4
MARGIN = 20 * mm
LABEL_W = 27 * mm


def register_fonts():
    """Segoe UI and Consolas on Windows, the built-in PDF fonts elsewhere."""
    fonts = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")
    wanted = {
        "Body": "segoeui.ttf",
        "Body-Bold": "segoeuib.ttf",
        "Body-Italic": "segoeuii.ttf",
        "Body-BoldItalic": "segoeuiz.ttf",
        "Mono": "consola.ttf",
    }
    paths = {name: os.path.join(fonts, f) for name, f in wanted.items()}
    if all(os.path.exists(p) for p in paths.values()):
        for name, path in paths.items():
            pdfmetrics.registerFont(TTFont(name, path))
        pdfmetrics.registerFontFamily(
            "Body", normal="Body", bold="Body-Bold", italic="Body-Italic", boldItalic="Body-BoldItalic"
        )
        return "Body", "Body-Bold", "Mono"
    return "Helvetica", "Helvetica-Bold", "Courier"


BODY, BOLD, MONO = register_fonts()

# The current report's glossary: md() links each term to its anchor on the Terms page.
TERMS = {"pattern": None, "anchors": {}}


def set_glossary(glossary, prefix):
    """Point md() at one report's terms. Anchors get a per-report prefix for combined PDFs."""
    anchors = {}
    for i, entry in enumerate(glossary):
        anchors[escape(entry["term"].strip("`"))] = f"{prefix}-{i}"
    forms = sorted(anchors, key=len, reverse=True)
    TERMS["anchors"] = anchors
    TERMS["pattern"] = (re.compile(r"(?<![\w-])(" + "|".join(re.escape(f) for f in forms) + r")(?![\w-])")
                        if forms else None)


def link_terms(escaped):
    if TERMS["pattern"] is None:
        return escaped
    return TERMS["pattern"].sub(
        lambda m: f'<a href="#{TERMS["anchors"][m.group(1)]}" color="{LINK}">{m.group(1)}</a>', escaped)


def md(text, link=True):
    """Turn **bold**, *italic* and `code` into ReportLab markup, escaping everything else.
    Glossary terms become links unless link is False (titles and headings stay plain)."""
    linked = link_terms if link else (lambda t: t)
    parts = re.split(r"(`[^`]+`)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append(f'<font face="{MONO}" size="8.5">{linked(escape(part[1:-1]))}</font>')
            continue
        part = linked(escape(part))
        part = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", part)
        part = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", part)
        out.append(part)
    return "".join(out)


styles = {
    "title": ParagraphStyle("title", fontName=BOLD, fontSize=24, leading=29, textColor=TEXT, spaceAfter=4),
    "intro": ParagraphStyle("intro", fontName=BODY, fontSize=11, leading=15.5, textColor=MUTED, spaceAfter=12),
    "h2": ParagraphStyle("h2", fontName=BOLD, fontSize=15, leading=19, textColor=TEXT, spaceBefore=14, spaceAfter=8),
    "problem": ParagraphStyle("problem", fontName=BOLD, fontSize=11.5, leading=15, textColor=TEXT),
    "tag": ParagraphStyle("tag", fontName=BOLD, fontSize=7.5, leading=15, alignment=TA_RIGHT),
    "label": ParagraphStyle("label", fontName=BOLD, fontSize=7, leading=9.5, textColor=LABEL),
    "cell": ParagraphStyle("cell", fontName=BODY, fontSize=9.5, leading=13.5, textColor=TEXT),
    "item": ParagraphStyle("item", fontName=BODY, fontSize=9.5, leading=13.5, textColor=TEXT, leftIndent=14,
                           bulletIndent=0, bulletFontName=BODY, spaceAfter=4),
    "lesson": ParagraphStyle("lesson", fontName=BODY, fontSize=9.5, leading=13.5, textColor=TEXT, leftIndent=14,
                             bulletIndent=0, bulletFontName=BOLD, bulletColor=ACCENT, spaceAfter=4),
    "term": ParagraphStyle("term", fontName=BODY, fontSize=9.5, leading=13.5, textColor=TEXT, spaceAfter=6),
    "note": ParagraphStyle("note", fontName=BODY, fontSize=8.5, leading=12, textColor=TEXT, leftIndent=14,
                           spaceBefore=6),
}


def panel(rows, bold_text=False):
    """A grey label | text table, one white gap between rows."""
    cell = styles["cell"]
    data = []
    for label, text in rows:
        body = f"<b>{md(text)}</b>" if bold_text else md(text)
        data.append([Paragraph(escape(label.upper()), styles["label"]), Paragraph(body, cell)])
    table = Table(data, colWidths=[LABEL_W, PAGE_W - 2 * MARGIN - LABEL_W])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PANEL),
        ("LINEBELOW", (0, 0), (-1, -2), 2, colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (0, -1), 10),
    ]))
    return table


def problem_block(number, problem):
    status = problem.get("status", "explained").lower()
    label, color = STATUS.get(status, (status.upper(), "#7A7A7A"))
    label = problem.get("status_label", label)
    heading = Table(
        [[Paragraph(f'<font color="#E2531F">{number:02d}</font>&nbsp;&nbsp;{md(problem["title"], link=False)}',
                    styles["problem"]),
          Paragraph(f'<font color="{color}">{escape(label)}</font>', styles["tag"])]],
        colWidths=[PAGE_W - 2 * MARGIN - 35 * mm, 35 * mm],
    )
    heading.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
    ]))
    rows = [(name, problem[key]) for name, key in
            (("What happened", "what"), ("Why", "why"), ("Fix", "fix"), ("Lesson", "lesson")) if problem.get(key)]
    return KeepTogether([heading, panel(rows), Spacer(1, 12)])


def report_story(report, number=1):
    set_glossary(report.get("glossary", []), f"r{number}")
    story = [Paragraph(md(report["title"], link=False), styles["title"])]
    if report.get("intro"):
        story.append(Paragraph(md(report["intro"]), styles["intro"]))
    if report.get("summary"):
        story += [panel([(r["label"], r["text"]) for r in report["summary"]]), Spacer(1, 6)]

    if report.get("problems"):
        story.append(Paragraph(md(report.get("problems_heading", "The problems, in the order they came up"),
                                  link=False), styles["h2"]))
        for i, problem in enumerate(report["problems"], 1):
            story.append(problem_block(i, problem))

    for section in report.get("sections", []):
        story += [CondPageBreak(40 * mm), Paragraph(md(section["heading"], link=False), styles["h2"]),
                  panel([(r["label"], r["text"]) for r in section["rows"]])]

    if report.get("lessons"):
        story += [CondPageBreak(50 * mm), Paragraph("Lessons to keep", styles["h2"])]
        for i, lesson in enumerate(report["lessons"], 1):
            story.append(Paragraph(md(lesson), styles["lesson"], bulletText=f"{i}."))
        if report.get("lessons_note"):
            story.append(Paragraph(md(report["lessons_note"]), styles["note"]))

    if report.get("todo"):
        story += [CondPageBreak(40 * mm), Paragraph("Still to do", styles["h2"]),
                  panel([(r["label"], r["text"]) for r in report["todo"]])]

    if report.get("review"):
        story += [CondPageBreak(60 * mm), Paragraph("Test yourself", styles["h2"]),
                  Paragraph("Answer from memory first. The answers are on the next page.", styles["intro"])]
        for i, item in enumerate(report["review"], 1):
            story.append(Paragraph(md(item["q"]), styles["item"], bulletText=f"{i}."))
        story += [PageBreak(), Paragraph("Answers", styles["h2"])]
        for i, item in enumerate(report["review"], 1):
            story.append(Paragraph(md(item["a"]), styles["item"], bulletText=f"{i}."))

    if report.get("glossary"):
        story += [CondPageBreak(60 * mm), Paragraph("Terms", styles["h2"])]
        for entry in report["glossary"]:
            anchor = TERMS["anchors"][escape(entry["term"].strip("`"))]
            term = md(entry["term"], link=False)
            story.append(Paragraph(f'<a name="{anchor}"/><b>{term}</b>: {md(entry["def"])}', styles["term"]))
    return story


def build(reports, out_path):
    footers = [f'{r.get("site", "")} · {r.get("footer_title", r["title"])} · {r.get("dates", "")}'.strip(" ·")
               for r in reports]
    current = {"footer": footers[0]}

    class ReportDoc(SimpleDocTemplate):
        # Drawn after the page's content, so a report that starts on this page has
        # already switched the footer text.
        def afterPage(self):
            canvas = self.canv
            canvas.saveState()
            canvas.setFillColor(ACCENT)
            canvas.rect(0, PAGE_H - 7 * mm, PAGE_W, 7 * mm, stroke=0, fill=1)
            canvas.setFont(BODY, 7.5)
            canvas.setFillColor(LABEL)
            canvas.drawString(MARGIN, 12 * mm, current["footer"])
            canvas.drawRightString(PAGE_W - MARGIN, 12 * mm, f"Page {self.page}")
            canvas.restoreState()

    class Footer(Spacer):
        """Zero-size marker that switches the footer text when a new report starts."""

        def __init__(self, text):
            super().__init__(0, 0)
            self.text = text

        def draw(self):
            current["footer"] = self.text

    story = []
    for i, report in enumerate(reports):
        if i:
            story.append(PageBreak())
        story.append(Footer(footers[i]))
        story += report_story(report, i + 1)

    doc = ReportDoc(out_path, pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN,
                    topMargin=22 * mm, bottomMargin=22 * mm,
                    title=reports[0]["title"], author=reports[0].get("site", ""))
    doc.build(story)


def main(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    reports = []
    for path in argv[1:-1]:
        with open(path, encoding="utf-8") as f:
            reports.append(json.load(f))
    build(reports, argv[-1])
    print(f"Wrote {argv[-1]}")


if __name__ == "__main__":
    main(sys.argv)
