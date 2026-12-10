"""One-page project summary as a PDF, requested by the user during step 2.

Run with:  cd Code && uv run python 05_project_summary_pdf.py

Reads   nothing (the text is set below; it follows Appendix.md > Research Question)
Writes  outputs/summary/Project_Summary.pdf

Sections, in the order the user specified: title, name, brief introduction, research
question, objective and specific objectives, hypothesis, data summary table. Nothing else.
Fails if the result is not exactly one page.
"""

from __future__ import annotations

from pathlib import Path

from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

CODE = Path(__file__).resolve().parent
OUT = CODE / "outputs" / "summary"
OUT.mkdir(parents=True, exist_ok=True)
PDF = OUT / "Project_Summary.pdf"

TITLE = "Risk Factors and Regional Prevalence of Malaria in Children Under Five in Uganda"
NAME = "Ekiru Ernest Ochepa"

INTRO = (
    "Malaria remains a major cause of illness among young children in Uganda, and a child's risk is linked to "
    "many factors. The 2018&ndash;19 Uganda Malaria Indicator Survey "
    "tested children under five for malaria and recorded their living conditions, and satellite products describe "
    "the rainfall, temperature and vegetation around each survey cluster. This project combines these sources to "
    "find which factors are most strongly associated with infection, to estimate how common malaria is in "
    "each region, and to explore with a transmission model how prevalence might change if more homes were sprayed "
    "with insecticide or had finished roofs."
)

QUESTION = (
    "Which factors are most strongly associated with malaria infection in children under five in Uganda, which "
    "regions have the highest malaria prevalence, and how might prevalence change if more homes were sprayed or had "
    "finished roofs?"
)

OBJECTIVE = (
    "To identify, using logistic regression, the factors associated with malaria infection in children under five "
    "in Uganda, to estimate how malaria prevalence varies across Uganda's regions, and to simulate how it might "
    "change under wider indoor residual spraying or improved roofing."
)

SPECIFIC = [
    "To identify factors most strongly associated with malaria infection, "
    "and estimate the size of each association (adjusted odds ratios from logistic regression).",
    "To estimate malaria prevalence among children under five in each region of Uganda and map it.",
    "To build a human&ndash;mosquito transmission model for each region, matched to its prevalence, and simulate "
    "\"what if\" increases in indoor residual spraying and in finished roofs.",
]

# (null, alternative) for each specific objective, in the same order
HYPOTHESES = [
    ("None of the factors is associated with malaria infection in children "
     "under five (every adjusted odds ratio equals 1).",
     "At least one factor is associated with malaria infection in children "
     "under five (at least one adjusted odds ratio differs from 1)."),
    ("Malaria prevalence among children under five is the same in every region of Uganda.",
     "Malaria prevalence among children under five differs between at least two regions of Uganda."),
    ("Raising indoor residual spraying coverage or the share of finished roofs changes modelled malaria prevalence "
     "by the same amount in every region.",
     "It changes modelled malaria prevalence by different amounts in different regions."),
]

DATA = [
    ["Data group", "Source dataset", "Variables"],
    ["Outcome", "UMIS 2018&ndash;19 Household Member Recode (UGPR7IFL)", "Malaria test result (microscopy)"],
    ["Child", "UMIS 2018&ndash;19 Household Member Recode (UGPR7IFL)",
     "Age in months; Sex; Slept under an insecticide-treated net"],
    ["Household", "UMIS 2018&ndash;19 Household Recode (UGHR7IFL)",
     "Wealth index; Floor material; Wall material; Roof material; Indoor residual spraying; Urban/rural residence"],
    ["Environmental", "CHIRPS daily rainfall; MODIS land surface temperature (MOD11A1); MODIS vegetation indices "
     "(MOD13Q1); NASA SMAP soil moisture (via Google Earth Engine)",
     "Rainfall (1 and 2 months before survey); Day and night land surface temperature (1 and 2 months before); "
     "NDVI; EVI; Soil moisture"],
    ["Geographic", "UMIS 2018&ndash;19 GPS clusters (UGGE7IFL); Uganda regions shapefile",
     "Cluster coordinates; Altitude; Region boundaries"],
    ["Survey design", "UMIS 2018&ndash;19 Household Member Recode (UGPR7IFL)", "Sample weight; Stratum; Cluster"],
]


def main() -> None:
    ss = getSampleStyleSheet()
    body = ParagraphStyle("body", parent=ss["Normal"], fontName="Helvetica", fontSize=9.5, leading=12.2)
    title = ParagraphStyle("title", parent=body, fontName="Helvetica-Bold", fontSize=14.5, leading=18,
                           alignment=TA_CENTER, spaceAfter=3)
    name = ParagraphStyle("name", parent=body, fontSize=10.5, alignment=TA_CENTER, spaceAfter=8)
    head = ParagraphStyle("head", parent=body, fontName="Helvetica-Bold", fontSize=10.5, leading=13,
                          spaceBefore=7, spaceAfter=2, textColor=colors.HexColor("#1F3B5C"))
    sub = ParagraphStyle("sub", parent=body, fontName="Helvetica-Bold", spaceBefore=3, spaceAfter=1)
    cell = ParagraphStyle("cell", parent=body, fontSize=8.6, leading=10.4)
    cellh = ParagraphStyle("cellh", parent=cell, fontName="Helvetica-Bold", textColor=colors.white)

    def hypotheses(pairs):
        # H<sub>0</sub>/H<sub>1</sub> via ReportLab markup: Unicode subscripts do not render in the base fonts
        hyp = ParagraphStyle("hyp", parent=body, leading=13.4, spaceAfter=1.5)  # room for the subscripts
        items = []
        for null, alt in pairs:
            items.append(ListItem([Paragraph(f"<b>H<sub>0</sub>:</b> {null}", hyp),
                                   Paragraph(f"<b>H<sub>1</sub>:</b> {alt}", hyp)], leftIndent=14))
        return ListFlowable(items, bulletType="1", bulletFormat="%s.", leftIndent=14, bulletFontSize=9.5)

    def numbered(items):
        return ListFlowable([ListItem(Paragraph(t, body), leftIndent=14) for t in items],
                            bulletType="1", bulletFormat="%s.", leftIndent=14, bulletFontSize=9.5)

    story = [
        Paragraph(TITLE, title),
        Paragraph(NAME, name),
        Paragraph("Brief Introduction", head), Paragraph(INTRO, body),
        Paragraph("Research Question", head), Paragraph(QUESTION, body),
        Paragraph("Objectives", head),
        Paragraph("Overall objective", sub), Paragraph(OBJECTIVE, body),
        Paragraph("Specific objectives", sub), numbered(SPECIFIC),
        Paragraph("Hypothesis", head), hypotheses(HYPOTHESES),
        Paragraph("Data Summary", head), Spacer(1, 2),
    ]

    rows = [[Paragraph(c, cellh if i == 0 else cell) for c in r] for i, r in enumerate(DATA)]
    table = Table(rows, colWidths=[2.5 * cm, 7.0 * cm, 7.9 * cm], repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3B5C")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#EEF2F6")]),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9AA8B6")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(table)

    doc = SimpleDocTemplate(str(PDF), pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm,
                            topMargin=1.5 * cm, bottomMargin=1.5 * cm, title=TITLE, author=NAME)
    doc.build(story)

    pages = len(PdfReader(str(PDF)).pages)
    print(f"wrote {PDF} ({pages} page{'s' if pages != 1 else ''})")
    assert pages == 1, "summary runs over one page"


if __name__ == "__main__":
    main()
