import io
import logging
from html.parser import HTMLParser

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)
from xml.sax.saxutils import escape

logger = logging.getLogger('ats_resume_scorer')


class HTMLTextExtractor(HTMLParser):
    """Extract readable text from HTML documents."""

    def __init__(self):
        super().__init__()
        self.blocks = []
        self.current_text = []
        self.current_style = "Normal"

    def handle_starttag(self, tag, attrs):
        if tag in ("h1", "h2", "h3", "p", "div", "li", "tr"):
            self.flush()

            if tag == "h1":
                self.current_style = "Title"
            elif tag in ("h2", "h3"):
                self.current_style = "Heading2"
            else:
                self.current_style = "Normal"

        elif tag == "br":
            self.current_text.append(" ")

    def handle_data(self, data):
        text = data.strip()
        if text:
            self.current_text.append(text)

    def handle_endtag(self, tag):
        if tag in ("h1", "h2", "h3", "p", "div", "li", "tr"):
            self.flush()

    def flush(self):
        text = " ".join(self.current_text).strip()

        if text:
            self.blocks.append((text, self.current_style))

        self.current_text = []
        self.current_style = "Normal"


def generate_combined_pdf(html_docs: dict[str, str]) -> bytes:

    if not html_docs:
        raise ValueError("No report content available.")

    buffer = io.BytesIO()

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="CustomTitle",
        parent=styles["Title"],
        fontSize=18,
        spaceAfter=20,
        textColor=colors.darkblue
    ))

    styles.add(ParagraphStyle(
        name="CustomHeading",
        parent=styles["Heading2"],
        fontSize=13,
        spaceBefore=12,
        spaceAfter=8
    ))

    story = []

    for index, (name, html_str) in enumerate(html_docs.items()):

        if index > 0:
            story.append(PageBreak())

        story.append(
            Paragraph(escape(str(name)), styles["CustomTitle"])
        )

        story.append(Spacer(1, 0.15 * inch))

        parser = HTMLTextExtractor()
        parser.feed(html_str or "")
        parser.flush()

        for text, style_name in parser.blocks:

            safe_text = escape(text)

            if style_name == "Title":
                style = styles["CustomTitle"]
            elif style_name == "Heading2":
                style = styles["CustomHeading"]
            else:
                style = styles["BodyText"]

            story.append(Paragraph(safe_text, style))
            story.append(Spacer(1, 6))

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch
    )

    document.build(story)

    pdf_bytes = buffer.getvalue()
    buffer.close()

    return pdf_bytes