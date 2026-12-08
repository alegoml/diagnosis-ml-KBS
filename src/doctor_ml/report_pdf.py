"""The consultation report as a PDF, with the same look as the report on the web page.

Owner: Joel (written by the AI tool at Alex's request, 2026-12-02).
It only lays out text that web.py has already prepared, so it contains no diagnostic
knowledge. It uses fpdf2 (pure Python, so it works the same on macOS and Windows) and
the IBM Plex fonts in static/fonts (SIL Open Font License, static/fonts/OFL.txt).
"""

from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

FONTS = Path(__file__).parent / "static" / "fonts"

# Colours of the team's design system (tokens.json), as RGB.
INK = (18, 33, 32)            # ink #122120
MUTED = (77, 95, 92)          # ink-muted #4d5f5c
CLINIC = (11, 107, 102)       # clinic #0b6b66
LINE = (213, 222, 219)        # line #d5dedb
TRACK = (230, 236, 234)       # empty part of a confidence bar
LEVEL_COLOURS = {"low": (44, 104, 174), "medium": (150, 90, 6), "high": (178, 58, 14)}

MARGIN = 18                   # mm
LABEL_WIDTH = 30              # mm, the left column of a card
PADDING = 6                   # mm, inside a card


class ReportPDF(FPDF):
    """An A4 page with the project's fonts and a page number at the bottom."""

    def __init__(self):
        """Set the page size, the margins and the IBM Plex fonts."""
        super().__init__(format="A4")
        self.set_margins(MARGIN, MARGIN, MARGIN)
        self.set_auto_page_break(True, margin=MARGIN)
        self.add_font("Plex", "", FONTS / "IBMPlexSans-Regular.ttf")
        self.add_font("Plex", "B", FONTS / "IBMPlexSans-SemiBold.ttf")
        self.add_font("PlexMono", "", FONTS / "IBMPlexMono-Regular.ttf")

    def footer(self):
        """Print the page number at the bottom right of every page."""
        self.set_y(-12)
        self.set_font("Plex", "", 8)
        self.set_text_color(*MUTED)
        self.cell(0, 4, f"Doctor ML report, page {self.page_no()} of {{nb}}", align="R")


def text(pdf, size, colour, value, width=0, style="", height=None, link=""):
    """Write a block of text that wraps, and move below it."""
    pdf.set_font("Plex", style, size)
    pdf.set_text_color(*colour)
    pdf.multi_cell(width, height or size * 0.5, value, align="L", new_x=XPos.LMARGIN,
                   new_y=YPos.NEXT, link=link)


def text_height(pdf, size, value, width, style=""):
    """How tall a block of text will be, without writing it."""
    pdf.set_font("Plex", style, size)
    return pdf.multi_cell(width, size * 0.5, value, dry_run=True, output="HEIGHT")


def card_rows(item):
    """The rows of a card, in the order of the design system's report card."""
    sources = "\n".join(f"{citation}." for citation, _ in item["sources"])
    return [("How to fix it", item["fix"], 10),
            ("Reasoning", item["reasoning"], 10),
            ("Source", sources, 8.5)]


def card_height(pdf, item, inner):
    """Height in mm of a diagnosis card, to know if it still fits on the page."""
    value_width = inner - LABEL_WIDTH
    height = PADDING * 2 + 8 + text_height(pdf, 9.5, item["description"], inner) + 3
    height += 7  # confidence row
    for _, value, size in card_rows(item):
        height += text_height(pdf, size, value, value_width) + 3
    return height + len(item["sources"]) * 4.5


def draw_card(pdf, item):
    """One diagnosis as a report card: title, description and labelled rows."""
    inner = pdf.epw - 2 * PADDING
    height = card_height(pdf, item, inner)
    if pdf.get_y() + height > pdf.h - MARGIN:
        pdf.add_page()
    top = pdf.get_y()
    left = pdf.l_margin + PADDING
    value_x = left + LABEL_WIDTH

    pdf.set_draw_color(*LINE)
    pdf.set_line_width(0.25)
    pdf.set_fill_color(255, 255, 255)
    pdf.rect(pdf.l_margin, top, pdf.epw, height, style="DF", round_corners=True,
             corner_radius=1.5)

    pdf.set_xy(left, top + PADDING)
    text(pdf, 15, CLINIC, item["title"], width=inner, style="B", height=8)
    pdf.set_x(left)
    text(pdf, 9.5, MUTED, item["description"], width=inner)
    pdf.ln(3)

    # Confidence: a bar whose length is the value, then the number and the word.
    y = pdf.get_y()
    pdf.set_xy(left, y)
    pdf.set_font("Plex", "", 8.5)
    pdf.set_text_color(*MUTED)
    pdf.cell(LABEL_WIDTH, 5, "Confidence")
    colour = LEVEL_COLOURS[item["level"]]
    pdf.set_fill_color(*TRACK)
    pdf.rect(value_x, y + 1.8, 36, 1.6, style="F", round_corners=True, corner_radius=0.8)
    pdf.set_fill_color(*colour)
    pdf.rect(value_x, y + 1.8, max(36 * item["cf"], 1.6), 1.6, style="F",
             round_corners=True, corner_radius=0.8)
    pdf.set_xy(value_x + 40, y)
    pdf.set_font("Plex", "B", 10)
    pdf.set_text_color(*colour)
    pdf.cell(10, 5, f"{item['cf']:.2f}")
    pdf.set_font("Plex", "", 10)
    pdf.cell(40, 5, item["word"])
    pdf.set_y(y + 7)

    for label, value, size in card_rows(item):
        y = pdf.get_y()
        pdf.set_xy(left, y)
        pdf.set_font("Plex", "", 8.5)
        pdf.set_text_color(*MUTED)
        pdf.cell(LABEL_WIDTH, 5, label)
        pdf.set_xy(value_x, y)
        text(pdf, size, INK if size >= 10 else MUTED, value, width=inner - LABEL_WIDTH)
        if label == "Source":
            for _, link in item["sources"]:
                pdf.set_x(value_x)
                text(pdf, 8.5, CLINIC, link, width=inner - LABEL_WIDTH, link=link)
        pdf.ln(3)
    pdf.set_y(top + height + 5)


def report_pdf(day: str, summary: str, items: list[dict], answers: list[tuple],
               note: str) -> bytes:
    """Build the PDF and return its bytes.

    items: one dict per diagnosis (title, description, cf, word, level, fix, reasoning,
    sources = [(citation, link)]); answers: (question, answer) pairs.
    """
    pdf = ReportPDF()
    pdf.add_page()
    text(pdf, 24, INK, "Doctor ML", style="B", height=11)
    text(pdf, 10, MUTED, f"Report of a consultation, {day}")
    pdf.ln(6)
    text(pdf, 11, INK, summary)
    pdf.ln(4)
    for item in items:
        draw_card(pdf, item)

    if pdf.get_y() + 30 > pdf.h - MARGIN:
        pdf.add_page()
    pdf.ln(2)
    text(pdf, 13, INK, "Your answers", style="B", height=7)
    pdf.ln(2)
    for question, answer in answers:
        y = pdf.get_y()
        needed = text_height(pdf, 9, question, pdf.epw * 0.68)
        if y + needed > pdf.h - MARGIN:
            pdf.add_page()
            y = pdf.get_y()
        text(pdf, 9, MUTED, question, width=pdf.epw * 0.68)
        bottom = pdf.get_y()
        pdf.set_xy(pdf.l_margin + pdf.epw * 0.72, y)
        text(pdf, 9, INK, answer, width=pdf.epw * 0.28, style="B")
        pdf.set_y(max(bottom, pdf.get_y()) + 1.5)

    pdf.ln(4)
    text(pdf, 8, MUTED, note)
    return bytes(pdf.output())
