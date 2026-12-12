from django.conf import settings
from django.db import models

class Job(models.Model):
    class Type(models.TextChoices):
        FULL_TIME="full-time","Full-time"; PART_TIME="part-time","Part-time"; CONTRACT="contract","Contract"; REMOTE="remote","Remote"
    title=models.CharField(max_length=160); company=models.CharField(max_length=120)
    location=models.CharField(max_length=120,default="Remote"); job_type=models.CharField(max_length=20,choices=Type.choices,default=Type.FULL_TIME)
    salary=models.CharField(max_length=80,blank=True); description=models.TextField()
    skills=models.CharField(max_length=300,blank=True,help_text="Comma-separated")
    employer=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="posted_jobs",null=True,blank=True)
    is_open=models.BooleanField(default=True); created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["-created_at"]
    def __str__(self): return f"{self.title} @ {self.company}"

class Application(models.Model):
    class Status(models.TextChoices):
        APPLIED="applied","Applied"; SCREENING="screening","Screening"; INTERVIEW="interview","Interview"; OFFER="offer","Offer"; REJECTED="rejected","Rejected"
    job=models.ForeignKey(Job,on_delete=models.CASCADE,related_name="applications")
    applicant=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="applications",null=True,blank=True)
    name=models.CharField(max_length=120); email=models.EmailField()
    cover_letter=models.TextField(blank=True); cv=models.FileField(upload_to="cvs/",blank=True,null=True)
    status=models.CharField(max_length=20,choices=Status.choices,default=Status.APPLIED)
    created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=["-created_at"]; unique_together=[("job","email")]
    def __str__(self): return f"{self.name} -> {self.job.title} ({self.status})"
