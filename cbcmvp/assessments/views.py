from urllib import request
from django.shortcuts import render, redirect
from .models import Student, AssessmentResult
from .utils import calculate_scores, determine_pathways, generate_pdf
from django.http import HttpResponse, Http404, FileResponse
import os
from weasyprint import HTML
from django.conf import settings
import json
# Landing page
def landing(request):
    return render(request, 'landing.html')

# Payment page
def payment(request):
    if request.method == 'POST':
        # Handle M-Pesa STK push here (simplified for MVP)
        return redirect('assessment')
    return render(request, 'payments.html')

# Assessment page
def assessment(request):
    if request.method == 'POST':
        answers_json = request.POST.get('answers_json')
        answers = json.loads(answers_json)

        student = Student.objects.create(
            name=request.POST.get('name'),
            parent_email=request.POST.get('email'),
            answers=answers
        )

        # Calculate trait scores (A/B/C/D)
        scores = calculate_scores(answers)

        # Save scores on student
        student.score_a = scores.get("A", 0)
        student.score_b = scores.get("B", 0)
        student.score_c = scores.get("C", 0)
        student.score_d = scores.get("D", 0)

        # Determine CBC pathways
        primary, secondary = determine_pathways(scores)
        student.primary_pathway = primary
        student.secondary_pathway = secondary

        # Generate PDF report
        student.pdf_file = generate_pdf(student)

        student.save()

        return redirect('results', student_id=student.id)

    return render(request, 'assessment.html')

# Results page
def results(request, student_id):
    student = Student.objects.get(id=student_id)
    return render(request, 'results.html', {'student': student})

def download_pdf(request, student_id):
    student = Student.objects.get(id=student_id)
    if not student.pdf_file:
        raise Http404("PDF not found.")
    
    pdf_path = os.path.join(settings.MEDIA_ROOT, student.pdf_file)

    if not os.path.exists(pdf_path):
        raise Http404("PDF not found.")
    return FileResponse(open(pdf_path, 'rb'), as_attachment=True, filename=student.pdf_file)
                    
# def assessment_post_highschool(request):
#     scores = calculate_scores(answers)
#     primary, secondary = determine_post_hs_pathways(scores)






















                  
