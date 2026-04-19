# backend/report_gen.py
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import datetime

def generate_pdf_report(file_name, verdict):
    report_path = f"{file_name}_report.pdf"
    c = canvas.Canvas(report_path, pagesize=letter)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(100, 750, "AURA Forensic Authenticity Report")
    
    c.setFont("Helvetica", 12)
    c.drawString(100, 730, f"Date: {datetime.datetime.now()}")
    c.drawString(100, 715, f"File Analyzed: {file_name}")
    
    c.setStrokeColorRGB(0.2, 0.2, 0.2)
    c.line(100, 700, 500, 700)
    
    c.drawString(100, 680, f"Final Verdict: {verdict}")
    c.drawString(100, 665, "Analysis: Neural patterns detected indicate synthetic manipulation.")
    
    c.save()
    return report_path