from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    parent_email = models.EmailField()
    assessment_type = models.CharField(
        max_length=3,
        choices=[('CBC', 'CBC'), ('UNI', 'UNI')],
        default='CBC'
    )
    payment_confirmed = models.BooleanField(default=False) # store answers as JSON
    answers = models.JSONField(null=True, blank=True) 
    created_at = models.DateTimeField(auto_now_add=True)
    # A/B/C/D scores
    score_a = models.IntegerField(default=0)
    score_b = models.IntegerField(default=0)
    score_c = models.IntegerField(default=0)
    score_d = models.IntegerField(default=0)
    # Trait scores
    creative = models.IntegerField(default=0)
    structured = models.IntegerField(default=0)
    investigative = models.IntegerField(default=0)
    practical = models.IntegerField(default=0)
    social = models.IntegerField(default=0)
    independent = models.IntegerField(default=0)
    leadership = models.IntegerField(default=0)
    support = models.IntegerField(default=0)
    risk = models.IntegerField(default=0)
    stability = models.IntegerField(default=0)
    expressive = models.IntegerField(default=0)
    technical = models.IntegerField(default=0)
    primary_pathway = models.CharField(max_length=50, null=True)
    secondary_pathway = models.CharField(max_length=50, null=True)
    pdf_file = models.FileField(upload_to='pdfs/', null=True, blank=True)

    def __str__(self):
        return self.name

class AssessmentResult(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    answers = models.JSONField()
    score_a = models.IntegerField()
    score_b = models.IntegerField()
    score_c = models.IntegerField()
    score_d = models.IntegerField()
    recommended_pathway = models.CharField(max_length=100)

    def __str__(self):
        return f"AssessmentResult {self.id} - {self.recommended_pathway}"