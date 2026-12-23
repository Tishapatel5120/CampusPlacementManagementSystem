from django.contrib import admin
from .models import Student, Company, JobOpportunity, Application


admin.site.register(Student)
admin.site.register(Company)
admin.site.register(JobOpportunity)
admin.site.register(Application)