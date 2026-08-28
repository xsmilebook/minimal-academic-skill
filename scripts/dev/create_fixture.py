from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def create_synthetic_paper(output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    pdf = canvas.Canvas(str(output), pagesize=letter)
    width, height = letter

    pdf.setTitle("Synthetic intervention response study")
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(54, height - 68, "Synthetic intervention response study")
    pdf.setFont("Helvetica", 10)
    pdf.drawString(54, height - 90, "A reproducible fixture for presentation generation tests")
    pdf.drawString(54, height - 110, "DOI intentionally unavailable")
    text = pdf.beginText(54, height - 150)
    text.setFont("Helvetica", 11)
    for line in (
        "Abstract",
        "We compare a control group with an intervention group in a synthetic experiment.",
        "The intervention increases response, while the small sample limits certainty.",
        "All numbers and figures on these pages are fabricated test data, not research claims.",
    ):
        text.textLine(line)
    pdf.drawText(text)
    pdf.showPage()

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(54, height - 60, "Methods")
    pdf.setFont("Helvetica", 11)
    pdf.drawString(54, height - 86, "Twenty synthetic samples were assigned equally to two groups.")
    steps = ["Recruit", "Randomize", "Measure", "Compare"]
    for index, step in enumerate(steps):
        x = 54 + index * 132
        pdf.setStrokeColor(colors.HexColor("#AAB2BD"))
        pdf.roundRect(x, height - 230, 108, 58, 6, stroke=1, fill=0)
        pdf.drawCentredString(x + 54, height - 200, step)
        if index < len(steps) - 1:
            pdf.line(x + 108, height - 201, x + 128, height - 201)
    pdf.drawString(
        54, height - 270, "Primary outcome: normalized response at day 7; n = 10 per group."
    )
    pdf.showPage()

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(54, height - 52, "Figure 1. Intervention improves response")
    plot_y = height - 380
    panel_width = 230
    for panel_index, title in enumerate(("A  Group means", "B  Individual values")):
        x0 = 54 + panel_index * 280
        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(x0, height - 90, title)
        pdf.setStrokeColor(colors.black)
        pdf.line(x0 + 28, plot_y, x0 + 28, plot_y + 230)
        pdf.line(x0 + 28, plot_y, x0 + panel_width, plot_y)
        pdf.setFont("Helvetica", 8)
        pdf.drawString(x0 + 4, plot_y + 218, "Response")
        pdf.drawString(x0 + 56, plot_y - 16, "Control")
        pdf.drawString(x0 + 150, plot_y - 16, "Intervention")
        values = (85, 155) if panel_index == 0 else (95, 165)
        for value_index, bar_height in enumerate(values):
            color = colors.HexColor("#6B7280") if value_index == 0 else colors.HexColor("#1769AA")
            pdf.setFillColor(color)
            pdf.rect(x0 + 60 + value_index * 92, plot_y, 48, bar_height, stroke=0, fill=1)
            pdf.setStrokeColor(colors.black)
            pdf.line(
                x0 + 84 + value_index * 92,
                plot_y + bar_height - 12,
                x0 + 84 + value_index * 92,
                plot_y + bar_height + 12,
            )
    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica", 10)
    pdf.drawString(54, 100, "Bars show mean +/- SD. Synthetic values; n = 10 per group.")
    pdf.showPage()

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(54, height - 60, "Limitations and conclusion")
    text = pdf.beginText(54, height - 100)
    text.setFont("Helvetica", 11)
    for line in (
        "The sample is small and the study contains one synthetic endpoint.",
        "The fixture does not support clinical, biological, or policy conclusions.",
        "Conclusion: the intervention group has a higher synthetic response in this dataset.",
    ):
        text.textLine(line)
    pdf.drawText(text)
    pdf.save()


if __name__ == "__main__":
    create_synthetic_paper(Path("tests/fixtures/synthetic-paper.pdf"))
