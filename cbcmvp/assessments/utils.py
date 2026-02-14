from weasyprint import HTML
from django.template.loader import render_to_string
from django.conf import settings
import os

def generate_pdf(student):
    html_string = render_to_string(
        "pdf_template.html",
        {"student": student}
    )

    os.makedirs(settings.MEDIA_ROOT, exist_ok=True)

    safe_name = student.name.replace(" ", "_")
    filename = f"{safe_name}_report.pdf"
    pdf_file_path = os.path.join(settings.MEDIA_ROOT, filename)

    HTML(string=html_string).write_pdf(pdf_file_path)

    return filename


def calculate_scores(answers):
    """Placeholder score calculation.

    Expects `answers` to be a mapping; returns A/B/C/D integer scores.
    This is intentionally simple and can be replaced with real logic.
    """
    return {"A": 0, "B": 0, "C": 0, "D": 0}


def determine_pathways(scores):
    """Placeholder pathway determination.

    Returns (primary, secondary) pathway strings based on scores.
    """
    return ("General", None)