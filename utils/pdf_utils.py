from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph


def generate_pdf(data, filename="Interview_Report.pdf"):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>PlacementPrep AI</b>", styles["Title"]))

    story.append(Paragraph("Interview Report", styles["Heading1"]))

    story.append(Paragraph(f"Overall Score: {data['overall_score']}", styles["BodyText"]))
    story.append(Paragraph(f"Technical: {data['technical']}", styles["BodyText"]))
    story.append(Paragraph(f"Communication: {data['communication']}", styles["BodyText"]))
    story.append(Paragraph(f"Problem Solving: {data['problem_solving']}", styles["BodyText"]))
    story.append(Paragraph(f"Confidence: {data['confidence']}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Strengths</b>", styles["Heading2"]))

    for s in data["strengths"]:
        story.append(Paragraph("• " + s, styles["BodyText"]))

    story.append(Paragraph("<br/><b>Weaknesses</b>", styles["Heading2"]))

    for w in data["weaknesses"]:
        story.append(Paragraph("• " + w, styles["BodyText"]))

    story.append(Paragraph("<br/><b>Suggestions</b>", styles["Heading2"]))

    for s in data["suggestions"]:
        story.append(Paragraph("• " + s, styles["BodyText"]))

    doc.build(story)

    return filename