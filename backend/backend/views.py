from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from employees.models import Employee
from users.models import User

def welcome(request):
    """Welcome page with Employee/HR choice"""
    return render(request, 'welcome.html')

def employee_portal(request):
    """Employee login/register page"""
    return render(request, 'employee_portal.html')

@require_http_methods(["POST"])
def employee_login(request):
    """Handle employee login"""
    username = request.POST.get('username')
    password = request.POST.get('password')
    
    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        return redirect('employee_dashboard')
    else:
        messages.error(request, 'Invalid username or password')
        return redirect('employee_portal')

@require_http_methods(["POST"])
def employee_register(request):
    """Handle employee registration"""
    try:
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        
        # Validate passwords match
        if password != password_confirm:
            messages.error(request, 'Passwords do not match')
            return redirect('employee_portal')
        
        # Check if user exists
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('employee_portal')
        
        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )
        
        # Create employee profile with all required fields
        monthly_income = int(request.POST.get('monthly_income', 50000))
        age = int(request.POST.get('age', 25))
        
        Employee.objects.create(
            user=user,
            full_name=f"{first_name} {last_name}",
            Department=request.POST.get('department', 'Sales'),
            JobRole=request.POST.get('job_role', 'Employee'),
            Age=age,
            MonthlyIncome=monthly_income,
            DailyRate=monthly_income // 22,
            HourlyRate=monthly_income // 160,
            MonthlyRate=monthly_income,
            YearsAtCompany=0,
            YearsInCurrentRole=0,
            YearsSinceLastPromotion=0,
            YearsWithCurrManager=0,
            TotalWorkingYears=max(0, age - 22),
            NumCompaniesWorked=1,
            Gender='Male',
            MaritalStatus='Single',
            DistanceFromHome=10,
            Education=3,  # Bachelor (numeric value)
            EducationField='Other',
            TrainingTimesLastYear=0,
            PerformanceRating=2,  # Good
            PercentSalaryHike=0,
            StockOptionLevel=0,
            JobSatisfaction=3,  # High
            EnvironmentSatisfaction=3,  # High
            WorkLifeBalance=3,  # Better
            JobInvolvement=3,  # High
            RelationshipSatisfaction=3,  # High
            OverTime='No',
            BusinessTravel='Travel_Rarely',
            JobLevel=2  # Junior
        )
        
        messages.success(request, 'Account created successfully! Please login.')
        return redirect('employee_portal')
    
    except Exception as e:
        messages.error(request, f'Error creating account: {str(e)}')
        return redirect('employee_portal')

@login_required(login_url='employee_portal')
def employee_dashboard(request):
    """Employee dashboard with profile and reviews"""
    try:
        employee = Employee.objects.get(user=request.user)
        context = {
            'employee': employee,
            'attrition_risk': f"{employee.attrition_risk * 100:.1f}%",
            'risk_category': employee.risk_category,
        }
        return render(request, 'employee_dashboard.html', context)
    except Employee.DoesNotExist:
        messages.error(request, 'Employee profile not found')
        return redirect('employee_portal')

@login_required(login_url='employee_portal')
@require_http_methods(["POST"])
def employee_submit_review(request):
    """Handle employee feedback submission"""
    try:
        employee = Employee.objects.get(user=request.user)
        
        # Get form data
        job_satisfaction = int(request.POST.get('job_satisfaction', 3))
        work_life_balance = int(request.POST.get('work_life_balance', 3))
        environment_satisfaction = int(request.POST.get('environment_satisfaction', 3))
        comments = request.POST.get('comments', '')

        # Employee model uses 1-4 scale, form sends 1-5 — clamp to 4
        employee.JobSatisfaction = min(job_satisfaction, 4)
        employee.WorkLifeBalance = min(work_life_balance, 4)
        employee.EnvironmentSatisfaction = min(environment_satisfaction, 4)

        # Re-run ML prediction with updated values
        from ml.predict import predict_employee
        risk_score, risk_category = predict_employee(employee)
        employee.attrition_risk = risk_score
        employee.risk_category = risk_category
        employee.save()

        # Create weekly review
        from datetime import datetime, timedelta
        today = datetime.now().date()
        week_start = today - timedelta(days=today.weekday())
        week_end = week_start + timedelta(days=6)
        
        from employees.models import WeeklyReview
        review = WeeklyReview.objects.update_or_create(
            employee=employee,
            week_start_date=week_start,
            defaults=dict(
                week_end_date=week_end,
                performance_rating=3,
                productivity_rating=3,
                quality_rating=3,
                teamwork_rating=3,
                job_satisfaction=job_satisfaction,
                environment_satisfaction=environment_satisfaction,
                work_life_balance=work_life_balance,
                manager_satisfaction=3,
                attrition_risk_level=risk_category,
                employee_comments=comments,
                is_completed=True
            )
        )
        
        messages.success(request, 'Feedback submitted successfully!')
        return redirect('employee_dashboard')
    
    except Exception as e:
        messages.error(request, f'Error submitting feedback: {str(e)}')
        return redirect('employee_dashboard')

def hr_dashboard(request):
    """HR dashboard with employee list and attrition data"""
    # Check if user is authenticated and is HR/Admin
    if not request.user.is_authenticated:
        return redirect('hr_login')
    
    # Check if user is staff/admin
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to access HR Dashboard')
        return redirect('welcome')
    
    try:
        employees = Employee.objects.all().select_related('user')
        total_employees = employees.count()
        high_risk_count = employees.filter(risk_category='High').count()
        medium_risk_count = employees.filter(risk_category='Medium').count()
        low_risk_count = employees.filter(risk_category='Low').count()
        high_risk_employees = employees.filter(risk_category='High')[:5]
        
        context = {
            'employees': employees,
            'total_employees': total_employees,
            'high_risk_count': high_risk_count,
            'medium_risk_count': medium_risk_count,
            'low_risk_count': low_risk_count,
            'high_risk_employees': high_risk_employees,
        }
        return render(request, 'hr_dashboard.html', context)
    except Exception as e:
        messages.error(request, f'Error loading HR dashboard: {str(e)}')
        return redirect('welcome')

def employee_logout(request):
    """Handle employee logout"""
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('welcome')

def hr_login(request):
    """HR login page"""
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('hr_dashboard')
    return render(request, 'hr_login.html')

@require_http_methods(["POST"])
def hr_login_submit(request):
    """Handle HR login"""
    username = request.POST.get('username')
    password = request.POST.get('password')
    
    user = authenticate(request, username=username, password=password)
    if user is not None and user.is_staff:
        login(request, user)
        return redirect('hr_dashboard')
    else:
        messages.error(request, 'Invalid credentials or insufficient permissions')
        return redirect('hr_login')

def hr_employee_details(request, employee_id):
    """View employee details and reviews"""
    if not request.user.is_authenticated or not request.user.is_staff:
        messages.error(request, 'You do not have permission to access this page')
        return redirect('welcome')
    
    try:
        employee = Employee.objects.get(id=employee_id)
        from employees.models import WeeklyReview
        reviews = WeeklyReview.objects.filter(employee=employee).order_by('-week_start_date')
        
        context = {
            'employee': employee,
            'reviews': reviews,
        }
        return render(request, 'employee_details.html', context)
    except Employee.DoesNotExist:
        messages.error(request, 'Employee not found')
        return redirect('hr_dashboard')

def hr_analytics_view(request):
    """HR Analytics Dashboard"""
    if not request.user.is_authenticated or not request.user.is_staff:
        messages.error(request, 'You do not have permission to access this page')
        return redirect('welcome')
    
    return render(request, 'hr_analytics.html')
