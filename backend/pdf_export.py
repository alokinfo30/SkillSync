from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def export_pdf(text: str, filename="resume.pdf"):
    c = canvas.Canvas(filename, pagesize=letter)
    # c.drawString(100, 750, "Resume")
    y = 750
    for line in text.split("\n"):
        c.drawString(50, y, line.strip())
        y -= 15
        if y < 50:  # new page if too long
            c.showPage()
            y = 750 
    c.save()
