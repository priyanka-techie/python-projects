from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_pdf(report, filename="resume_report.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    y = height - 50
    c.setFont("Helvetica", 12)

    c.drawString(50, y, "AI Resume Analysis Report")
    y -= 40

    c.drawString(50, y, f"Match Score: {report['match_score']}%")
    y -= 30

    c.drawString(50, y, "Matched Required Skills:")
    y -= 20
    for skill in report["matched_required"]:
        c.drawString(70, y, f"- {skill}")
        y -= 20

    y -= 10
    c.drawString(50, y, "Missing Required Skills:")
    y -= 20
    for skill in report["missing_required"]:
        c.drawString(70, y, f"- {skill}")
        y -= 20

    y -= 10
    c.drawString(50, y, "Resume Improvement Suggestions:")
    y -= 20
    for s in report.get("resume_suggestions", []):
        c.drawString(70, y, f"- {s}")
        y -= 20

    c.save()
