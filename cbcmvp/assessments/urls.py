from django.urls import path
from .views import assessment, download_pdf, landing, payment, results, assessment_type

urlpatterns = [
    path('', landing, name='landing'),
    path('start/', assessment_type, name='assessment_type'),
    path('payment/', payment, name='payment'),
    path('assessment/<str:mode>/', assessment, name='assessment'),
    path('results/<int:student_id>/', results, name='results'),
    path('download-pdf/<int:student_id>/', download_pdf, name='download_pdf'),
]
