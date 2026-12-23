
from django.db import models
from django.contrib.auth.models import User


class Student(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=100)

    enrollment_number = models.CharField(max_length=30, unique=True)

    branch = models.CharField(max_length=50)

    graduation_year = models.IntegerField()

    cgpa = models.DecimalField(max_digits=4, decimal_places=2)

    active_backlogs = models.IntegerField(default=0)

    skills = models.TextField(blank=True)

    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.full_name


class Company(models.Model):

    company_name = models.CharField(max_length=100, unique=True)

    description = models.TextField(blank=True)

    website = models.URLField(blank=True)

    location = models.CharField(max_length=100)

    contact_email = models.EmailField()

    def __str__(self):
        return self.company_name

class JobOpportunity(models.Model):

    company = models.ForeignKey(Company, on_delete=models.CASCADE)

    job_title = models.CharField(max_length=100)

    description = models.TextField()

    minimum_cgpa = models.DecimalField(max_digits=4, decimal_places=2)

    eligible_branches = models.CharField(max_length=200)

    maximum_backlogs = models.IntegerField(default=0)

    application_deadline = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.job_title

class Application(models.Model):

    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    job = models.ForeignKey(JobOpportunity, on_delete=models.CASCADE)

    applied_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        default='Applied'
    )

    class Meta:
        unique_together = ('student', 'job')

    def __str__(self):
        return f"{self.student.full_name} - {self.job.job_title}"