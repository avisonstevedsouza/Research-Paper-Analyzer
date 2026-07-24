from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os

def save_pdf(report_text, filename="output/final_report.pdf"):
    os.makedirs("output", exist_ok=True)

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Research Paper Analyzer</b>", styles["Title"]))
    story.append(Paragraph("<br/>", styles["Normal"]))

    for line in report_text.split("\n"):
        story.append(Paragraph(line.replace("\t", "&nbsp;&nbsp;&nbsp;&nbsp;"), styles["BodyText"]))

    doc.build(story)

    print(f"Saved PDF: {filename}")