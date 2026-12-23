 
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.utils import timezone
from decimal import Decimal, InvalidOperation

from .models import Student, Company, JobOpportunity, Application


# 1. Student Registration
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        full_name = request.POST.get('full_name', '').strip()
        enrollment_number = request.POST.get('enrollment_number', '').strip()
        branch = request.POST.get('branch', '').strip()
        graduation_year = request.POST.get('graduation_year', '').strip()
        cgpa = request.POST.get('cgpa', '').strip()
        active_backlogs = request.POST.get('active_backlogs', '').strip()
        skills = request.POST.get('skills', '').strip()
        phone = request.POST.get('phone', '').strip()

        # Required field validation
        if not username or not password or not enrollment_number:
            messages.error(
                request,
                'Username, password and enrollment number are required.'
            )
            return redirect('register')

        if not full_name or not branch:
            messages.error(
                request,
                'Full name and branch are required.'
            )
            return redirect('register')

        # Phone number validation
        if (
            not phone.isdigit()
            or len(phone) != 10
            or phone[0] not in '6789'
        ):
            messages.error(
                request,
                'Please enter a valid 10-digit Indian mobile number.'
            )
            return redirect('register')

        # Graduation year validation
        try:
            graduation_year = int(graduation_year)

            if graduation_year < 1900 or graduation_year > 2100:
                raise ValueError

        except (ValueError, TypeError):
            messages.error(
                request,
                'Please enter a valid graduation year.'
            )
            return redirect('register')

        # CGPA validation
        try:
            cgpa = Decimal(cgpa)

            if not cgpa.is_finite() or cgpa < 0 or cgpa > 10:
                raise ValueError

        except (InvalidOperation, ValueError, TypeError):
            messages.error(
                request,
                'CGPA must be a number between 0 and 10.'
            )
            return redirect('register')

        # Active backlogs validation
        try:
            active_backlogs = int(active_backlogs)

            if active_backlogs < 0:
                raise ValueError

        except (ValueError, TypeError):
            messages.error(
                request,
                'Active backlogs cannot be negative.'
            )
            return redirect('register')

        # Duplicate username validation
        if User.objects.filter(username__iexact=username).exists():
            messages.error(
                request,
                'Username already exists. Please choose another.'
            )
            return redirect('register')

        # Duplicate enrollment validation
        if Student.objects.filter(
            enrollment_number__iexact=enrollment_number
        ).exists():
            messages.error(
                request,
                'This enrollment number is already registered.'
            )
            return redirect('register')

        try:
            with transaction.atomic():
                user = User.objects.create_user(
                    username=username,
                    password=password
                )

                Student.objects.create(
                    user=user,
                    full_name=full_name,
                    enrollment_number=enrollment_number,
                    branch=branch,
                    graduation_year=graduation_year,
                    cgpa=cgpa,
                    active_backlogs=active_backlogs,
                    skills=skills,
                    phone=phone
                )

            messages.success(
                request,
                'Registration successful. Please login.'
            )
            return redirect('login')

        except IntegrityError:
            messages.error(
                request,
                'This username or enrollment number is already registered.'
            )

        except (ValueError, TypeError):
            messages.error(
                request,
                'Please enter valid registration details.'
            )

    return render(request, 'register.html')


# 2. Student Login
def student_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            if user.is_staff:
                messages.error(request, 'Please use Admin Login.')
                return redirect('login')

            if not Student.objects.filter(user=user).exists():
                messages.error(request, 'Student profile not found.')
                return redirect('login')

            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


# 3. Student Dashboard
@login_required(login_url='login')
def dashboard(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')

    student = get_object_or_404(Student, user=request.user)

    return render(request, 'dashboard.html', {
        'student': student
    })


# 4. Logout
@login_required(login_url='login')
def student_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('dashboard')


# 5. Update Student Profile
@login_required(login_url='login')
def update_profile(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')

    student = get_object_or_404(Student, user=request.user)

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        branch = request.POST.get('branch', '').strip()
        graduation_year = request.POST.get('graduation_year', '').strip()
        cgpa = request.POST.get('cgpa', '').strip()
        active_backlogs = request.POST.get('active_backlogs', '').strip()
        skills = request.POST.get('skills', '').strip()
        phone = request.POST.get('phone', '').strip()

        # Required field validation
        if not full_name or not branch:
            messages.error(
                request,
                'Full name and branch are required.'
            )
            return redirect('update_profile')

        # Phone number validation
        if (
            not phone.isdigit()
            or len(phone) != 10
            or phone[0] not in '6789'
        ):
            messages.error(
                request,
                'Please enter a valid 10-digit Indian mobile number.'
            )
            return redirect('update_profile')

        # Graduation year validation
        try:
            graduation_year = int(graduation_year)

            if graduation_year < 1900 or graduation_year > 2100:
                raise ValueError

        except (ValueError, TypeError):
            messages.error(
                request,
                'Please enter a valid graduation year.'
            )
            return redirect('update_profile')

        # CGPA validation
        try:
            cgpa = Decimal(cgpa)

            if not cgpa.is_finite() or cgpa < 0 or cgpa > 10:
                raise ValueError

        except (InvalidOperation, ValueError, TypeError):
            messages.error(
                request,
                'CGPA must be a number between 0 and 10.'
            )
            return redirect('update_profile')

        # Active backlogs validation
        try:
            active_backlogs = int(active_backlogs)

            if active_backlogs < 0:
                raise ValueError

        except (ValueError, TypeError):
            messages.error(
                request,
                'Active backlogs cannot be negative.'
            )
            return redirect('update_profile')

        # Save only after all validations pass
        student.full_name = full_name
        student.branch = branch
        student.graduation_year = graduation_year
        student.cgpa = cgpa
        student.active_backlogs = active_backlogs
        student.skills = skills
        student.phone = phone

        student.save()

        messages.success(
            request,
            'Profile updated successfully.'
        )
        return redirect('dashboard')

    return render(request, 'update_profile.html', {
        'student': student
    })


# 6. Manage Companies
@login_required(login_url='admin_login')
def manage_companies(request):
    if not request.user.is_staff:
        messages.error(request, 'You are not authorized.')
        return redirect('admin_login')

    companies = Company.objects.all().order_by('company_name')

    if request.method == 'POST':
        try:
            Company.objects.create(
                company_name=request.POST.get('company_name'),
                description=request.POST.get('description'),
                website=request.POST.get('website'),
                location=request.POST.get('location'),
                contact_email=request.POST.get('contact_email')
            )
            messages.success(request, 'Company added successfully.')
        except IntegrityError:
            messages.error(request, 'Company already exists.')

        return redirect('manage_companies')

    return render(request, 'manage_companies.html', {
        'companies': companies
    })


# 7. Edit Company
@login_required(login_url='admin_login')
def edit_company(request, company_id):
    if not request.user.is_staff:
        messages.error(request, 'You are not authorized.')
        return redirect('admin_login')

    company = get_object_or_404(Company, id=company_id)

    if request.method == 'POST':
        company.company_name = request.POST.get('company_name')
        company.description = request.POST.get('description')
        company.website = request.POST.get('website')
        company.location = request.POST.get('location')
        company.contact_email = request.POST.get('contact_email')

        try:
            company.save()
            messages.success(request, 'Company updated successfully.')
            return redirect('manage_companies')
        except IntegrityError:
            messages.error(request, 'Company name already exists.')

    return render(request, 'edit_company.html', {
        'company': company
    })


# 8. Delete Company
@login_required(login_url='admin_login')
def delete_company(request, company_id):
    if not request.user.is_staff:
        messages.error(request, 'You are not authorized.')
        return redirect('admin_login')

    company = get_object_or_404(Company, id=company_id)

    if request.method == 'POST':
        company.delete()
        messages.success(request, 'Company deleted successfully.')

    return redirect('manage_companies')


# 9. Manage Jobs
@login_required(login_url='admin_login')
def manage_jobs(request):
    if not request.user.is_staff:
        messages.error(request, 'You are not authorized.')
        return redirect('admin_login')

    jobs = JobOpportunity.objects.select_related(
        'company'
    ).order_by('-created_at')

    return render(request, 'manage_jobs.html', {
        'jobs': jobs
    })


# 10. Add Job
@login_required(login_url='admin_login')
def add_job(request):
    if not request.user.is_staff:
        messages.error(request, 'You are not authorized.')
        return redirect('admin_login')

    companies = Company.objects.all()

    if request.method == 'POST':
        try:
            JobOpportunity.objects.create(
                company_id=request.POST.get('company'),
                job_title=request.POST.get('job_title'),
                description=request.POST.get('description'),
                minimum_cgpa=request.POST.get('minimum_cgpa'),
                eligible_branches=request.POST.get('eligible_branches'),
                maximum_backlogs=request.POST.get('maximum_backlogs'),
                application_deadline=request.POST.get('application_deadline')
            )

            messages.success(request, 'Job added successfully.')
            return redirect('manage_jobs')

        except (IntegrityError, ValueError, TypeError):
            messages.error(
                request,
                'Could not add job. Please check the details.'
            )

    return render(request, 'add_job.html', {
        'companies': companies
    })


# 11. Edit Job
@login_required(login_url='admin_login')
def edit_job(request, job_id):
    if not request.user.is_staff:
        messages.error(request, 'You are not authorized.')
        return redirect('admin_login')

    job = get_object_or_404(JobOpportunity, id=job_id)
    companies = Company.objects.all()

    if request.method == 'POST':
        job.company_id = request.POST.get('company')
        job.job_title = request.POST.get('job_title')
        job.description = request.POST.get('description')
        job.minimum_cgpa = request.POST.get('minimum_cgpa')
        job.eligible_branches = request.POST.get('eligible_branches')
        job.maximum_backlogs = request.POST.get('maximum_backlogs')
        job.application_deadline = request.POST.get('application_deadline')

        try:
            job.save()
            messages.success(request, 'Job updated successfully.')
            return redirect('manage_jobs')
        except (IntegrityError, ValueError, TypeError):
            messages.error(
                request,
                'Could not update job. Check the details.'
            )

    return render(request, 'edit_job.html', {
        'job': job,
        'companies': companies
    })


# 12. Delete Job
@login_required(login_url='admin_login')
def delete_job(request, job_id):
    if not request.user.is_staff:
        messages.error(request, 'You are not authorized.')
        return redirect('admin_login')

    job = get_object_or_404(JobOpportunity, id=job_id)

    if request.method == 'POST':
        job.delete()
        messages.success(request, 'Job deleted successfully.')

    return redirect('manage_jobs')


# 13. Check Eligibility
def check_eligibility(student, job):
    eligible_branches = [
        branch.strip().lower()
        for branch in job.eligible_branches.split(',')
    ]

    return (
        student.cgpa >= job.minimum_cgpa
        and student.branch.strip().lower() in eligible_branches
        and student.active_backlogs <= job.maximum_backlogs
    )


# 14. Student Job Opportunities
@login_required(login_url='login')
def student_jobs(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')

    student = get_object_or_404(Student, user=request.user)

    jobs = JobOpportunity.objects.select_related(
        'company'
    ).order_by('-created_at')

    for job in jobs:
        job.is_eligible = check_eligibility(student, job)

        job.already_applied = Application.objects.filter(
            student=student,
            job=job
        ).exists()

        reasons = []

        if student.cgpa < job.minimum_cgpa:
            reasons.append(
                f'Your CGPA is below the required {job.minimum_cgpa}.'
            )

        eligible_branches = [
            branch.strip().lower()
            for branch in job.eligible_branches.split(',')
        ]

        if student.branch.strip().lower() not in eligible_branches:
            reasons.append(
                f'Your branch ({student.branch}) is not eligible.'
            )

        if student.active_backlogs > job.maximum_backlogs:
            reasons.append(
                f'You have more active backlogs than the allowed '
                f'{job.maximum_backlogs}.'
            )

        job.ineligibility_reasons = reasons

    return render(request, 'student_jobs.html', {
        'jobs': jobs,
        'student': student
    })


# 15. Apply for Job
@login_required(login_url='login')
def apply_job(request, job_id):
    if request.user.is_staff:
        return redirect('admin_dashboard')

    student = get_object_or_404(Student, user=request.user)
    job = get_object_or_404(JobOpportunity, id=job_id)

    if request.method == 'POST':

        # Check application deadline
        if job.application_deadline < timezone.localdate():
            messages.error(
                request,
                'The application deadline has passed. You cannot apply.'
            )
            return redirect('student_jobs')

        # Check student eligibility
        if not check_eligibility(student, job):
            messages.error(
                request,
                'You are not eligible for this job.'
            )
            return redirect('student_jobs')

        # Prevent duplicate applications
        try:
            Application.objects.create(
                student=student,
                job=job
            )
            messages.success(
                request,
                'Application submitted successfully.'
            )
        except IntegrityError:
            messages.warning(
                request,
                'You have already applied for this job.'
            )

    return redirect('student_jobs')


# 16. My Applications
@login_required(login_url='login')
def my_applications(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')

    student = get_object_or_404(Student, user=request.user)

    applications = Application.objects.select_related(
        'job',
        'job__company'
    ).filter(
        student=student
    ).order_by('-applied_at')

    return render(request, 'my_applications.html', {
        'applications': applications,
        'student': student
    })


# 17. Admin Login
def admin_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('admin_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')

        messages.error(request, 'Invalid admin username or password.')

    return render(request, 'admin_login.html')


# 18. Admin Application Management
@login_required(login_url='admin_login')
def admin_applications(request):
    if not request.user.is_staff:
        messages.error(request, 'You are not authorized.')
        return redirect('admin_login')

    applications = Application.objects.select_related(
        'student',
        'job',
        'job__company'
    ).order_by('-applied_at')

    if request.method == 'POST':
        application_id = request.POST.get('application_id')
        new_status = request.POST.get('status')

        allowed_statuses = [
            'Applied',
            'Shortlisted',
            'Selected',
            'Rejected'
        ]

        if new_status in allowed_statuses:
            application = get_object_or_404(
                Application,
                id=application_id
            )
            application.status = new_status
            application.save()
            messages.success(request, 'Application status updated.')
        else:
            messages.error(request, 'Invalid application status.')

        return redirect('admin_applications')

    return render(request, 'admin_applications.html', {
        'applications': applications
    })


# 19. Admin Dashboard
@login_required(login_url='admin_login')
def admin_dashboard(request):
    if not request.user.is_staff:
        messages.error(
            request,
            'You are not authorized to access this page.'
        )
        return redirect('admin_login')

    context = {
        'total_students': Student.objects.count(),
        'total_companies': Company.objects.count(),
        'total_jobs': JobOpportunity.objects.count(),
        'total_applications': Application.objects.count(),
        'shortlisted_applications': Application.objects.filter(
            status='Shortlisted'
        ).count(),
        'selected_applications': Application.objects.filter(
            status='Selected'
        ).count(),
    }

    return render(request, 'admin_dashboard.html', context)
