from django.shortcuts import render, redirect
from .models import Student
from .utils import calculate_scores, determine_pathways, generate_pdf, get_question_set
from django.http import Http404, FileResponse
from django.conf import settings
import json


def landing(request):
    return render(request, 'landing.html')


def assessment_type(request):
    return render(request, 'assessment_type.html')


def payment(request):
    mode = request.POST.get('mode') or request.GET.get('mode')
    if mode not in ('CBC', 'UNI'):
        return redirect('assessment_type')

    if request.method == 'POST':
        return redirect('assessment', mode=mode)

    return render(request, 'payments.html', {'mode': mode})


def assessment(request, mode=None):
    if request.method == 'POST':
        assessment_type = request.POST.get('assessment_type')
        if assessment_type not in ('CBC', 'UNI'):
            return redirect('assessment_type')

        answers_json = request.POST.get('answers_json')
        answers = json.loads(answers_json)

        student = Student.objects.create(
            name=request.POST.get('name'),
            parent_email=request.POST.get('email'),
            assessment_type=assessment_type,
            answers=answers
        )

        score_data = calculate_scores(answers, assessment_type)

        student.score_a = score_data['letters'].get('A', 0)
        student.score_b = score_data['letters'].get('B', 0)
        student.score_c = score_data['letters'].get('C', 0)
        student.score_d = score_data['letters'].get('D', 0)

        primary, secondary = determine_pathways(score_data['pathways'])
        student.primary_pathway = primary
        student.secondary_pathway = secondary

        student.pdf_file = generate_pdf(student)
        student.save()

        return redirect('results', student_id=student.id)

    if mode not in ('CBC', 'UNI'):
        return redirect('assessment_type')

    questions = get_question_set(mode)
    return render(request, 'assessment.html', {'questions': questions, 'mode': mode})


def results(request, student_id):
    student = Student.objects.get(id=student_id)
    return render(request, 'results.html', {'student': student})


def download_pdf(request, student_id):
    student = Student.objects.get(id=student_id)
    if not student.pdf_file:
        raise Http404('PDF not found.')

    try:
        pdf_file = student.pdf_file
        return FileResponse(pdf_file.open('rb'), as_attachment=True, filename=pdf_file.name)
    except (ValueError, FileNotFoundError, OSError):
        raise Http404('PDF not found.')
