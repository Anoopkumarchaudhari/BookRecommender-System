from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.pdfgen import canvas


def generate_certificate(name, course, date, output_path):
    c = canvas.Canvas(output_path, pagesize=letter)

    width, height = letter

    # Add certificate background (optional)
    c.setFillColor(colors.white)
    c.rect(0, 0, width, height, fill=True)

    # Title
    c.setFont("Helvetica-Bold", 24)
    c.setFillColor(colors.black)
    c.drawCentredString(width / 2, height - 100, "Certificate of Completion")

    # Content
    c.setFont("Helvetica", 18)
    c.setFillColor(colors.black)
    c.drawCentredString(width / 2, height - 200, f"Presented to {name}")
    c.drawCentredString(width / 2, height - 250, f"For successfully completing the course: {course}")
    c.drawCentredString(width / 2, height - 300, f"Date: {date}")

    # Signature Section (Optional)
    c.setFont("Helvetica", 12)
    c.setFillColor(colors.grey)
    c.drawString(100, 100, "Instructor's Signature: _______________")

    # Save PDF
    c.save()


# Example usage
generate_certificate("John Doe", "Python Programming 101", "April 30, 2025", "certificate_john_doe.pdf")
