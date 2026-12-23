from django.urls import path
from . import views

urlpatterns = [

    # Student Authentication
    path('register/', views.register, name='register'),
    path('login/', views.student_login, name='login'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.student_logout, name='logout'),
    path('profile/update/', views.update_profile, name='update_profile'),

    # Company Management
    path('companies/', views.manage_companies, name='manage_companies'),
    path('companies/edit/<int:company_id>/', views.edit_company, name='edit_company'),
    path('companies/delete/<int:company_id>/', views.delete_company, name='delete_company'),

    # Job Management
    path('jobs/', views.manage_jobs, name='manage_jobs'),
    path('jobs/add/', views.add_job, name='add_job'),
    path('jobs/edit/<int:job_id>/', views.edit_job, name='edit_job'),
    path('jobs/delete/<int:job_id>/', views.delete_job, name='delete_job'),

    # Student Job Opportunities
    path('student/jobs/', views.student_jobs, name='student_jobs'),

    # Job Application
    path('student/apply/<int:job_id>/', views.apply_job, name='apply_job'),

    # Student Application History
    path('student/applications/', views.my_applications, name='my_applications'),

    # Admin Dashboard
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    # Admin Application Management
    path('admin/applications/', views.admin_applications, name='admin_applications'),

]