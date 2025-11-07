from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib import colors
from PyPDF2 import PdfReader, PdfWriter
import os

def generate_protected_pdf(employee, salary, folder="pdfs"):
    os.makedirs(folder, exist_ok=True)

    filename = f"{employee.first_name}_{employee.last_name}_{salary.date.strftime('%Y_%m')}.pdf"
    filepath = os.path.join(folder, filename)

    c = canvas.Canvas(filepath, pagesize=A4)
    c.setFont("Helvetica", 12)

    y = 700
    c.drawString(50, y, f"Employee Name: {employee.first_name} {employee.last_name}")
    y -= 20
    c.drawString(50, y, f"Employee ID: {employee.id}")
    y -= 20
    c.drawString(50, y, f"CNP: {employee.cnp}")
    y -= 20
    c.drawString(50, y, f"Email: {employee.email}")
    y -= 20
    c.drawString(50, y, f"Salary for {salary.date.strftime('%B %Y')}: {salary.amount} RON")
    c.showPage()
    c.save()

    reader = PdfReader(filepath)
    writer = PdfWriter()
    writer.append_pages_from_reader(reader)
    writer.encrypt(user_password=employee.cnp, owner_password=None)

    protected_path = os.path.join(folder, f"protected_{filename}")
    with open(protected_path, "wb") as f:
        writer.write(f)

    os.remove(filepath)
    return protected_path
