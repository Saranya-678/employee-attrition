from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, BasePermission
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q, Count, Avg
from django.db.models.functions import TruncMonth
from datetime import datetime, timedelta
from .serializers import (
    EmployeeSerializer, WeeklyReviewSerializer, WeeklyReviewCreateSerializer,
)
from .models import Employee, WeeklyReview


# ─── Custom Permissions ────────────────────────────────────────────────────────

class IsHRUser(BasePermission):
    """Allow only authenticated users with role='HR'."""
    def has_permission(self, request, view):
        return bool(
            request.user and
            request.user.is_authenticated and
            getattr(request.user, 'role', '') == 'HR'
        )


class IsOwnerOrHR(BasePermission):
    """Allow an employee to access their own data, or HR to access any."""
    def has_object_permission(self, request, view, obj):
        if getattr(request.user, 'role', '') == 'HR':
            return True
        return obj.user == request.user


# ─── Employee Endpoints ────────────────────────────────────────────────────────

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_employee(request):
    """Create employee profile for the logged-in user."""
    user = request.user
    data = request.data.copy()
    data.pop('username', None)
    data.pop('email', None)
    data.pop('password', None)

    if hasattr(user, 'employee'):
        return Response({
            "error": "Employee profile already exists for this user",
            "employee": EmployeeSerializer(user.employee).data
        }, status=400)

    try:
        employee = Employee.objects.create(user=user, **data)
        try:
            from ml.predict import predict_employee
            prob, category = predict_employee(employee)
            employee.attrition_risk = prob
            employee.risk_category = category
            employee.save()
        except Exception as e:
            pass  # Prediction failure is non-fatal
        return Response({
            "message": "Employee profile created successfully",
            "employee": EmployeeSerializer(employee).data
        })
    except Exception as e:
        return Response({"error": f"Failed to create profile: {str(e)}"}, status=400)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def list_employees(request):
    employees = Employee.objects.select_related('user').all()
    serializer = EmployeeSerializer(employees, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def check_employee_profile(request, user_id):
    """Check if the logged-in user has a profile (employees only check their own)."""
    if request.user.id != user_id and getattr(request.user, 'role', '') != 'HR':
        return Response({"error": "Permission denied"}, status=403)
    try:
        from users.models import User
        user = User.objects.get(id=user_id)
        employee = Employee.objects.get(user=user)
        return Response({"exists": True, "employee": EmployeeSerializer(employee).data})
    except (Employee.DoesNotExist,):
        return Response({"exists": False})
    except Exception as e:
        return Response({"error": str(e)}, status=400)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def employee_details(request, employee_id=None, id=None):
    lookup_id = employee_id or id
    try:
        employee = Employee.objects.select_related('user').get(id=lookup_id)
        # Employees can only see their own profile
        if getattr(request.user, 'role', '') != 'HR' and employee.user != request.user:
            return Response({"error": "Permission denied"}, status=403)
        return Response(EmployeeSerializer(employee).data)
    except Employee.DoesNotExist:
        return Response({"error": "Employee not found"}, status=404)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def search_employees(request):
    query = request.GET.get('q', '').strip()[:100]  # limit input length
    department = request.GET.get('department', '')
    risk = request.GET.get('risk', '')

    employees = Employee.objects.select_related('user').all()

    if query:
        employees = employees.filter(
            Q(full_name__icontains=query) |
            Q(Department__icontains=query) |
            Q(JobRole__icontains=query)
        )
    if department:
        employees = employees.filter(Department=department)
    if risk:
        employees = employees.filter(risk_category=risk)

    return Response(EmployeeSerializer(employees, many=True).data)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def update_employee_satisfaction(request, employee_id):
    """Update satisfaction fields. Employees update their own; HR can update any."""
    try:
        employee = Employee.objects.get(id=employee_id)
    except Employee.DoesNotExist:
        return Response({"error": "Employee not found"}, status=404)

    if getattr(request.user, 'role', '') != 'HR' and employee.user != request.user:
        return Response({"error": "Permission denied"}, status=403)

    allowed_fields = [
        'JobSatisfaction', 'WorkLifeBalance', 'EnvironmentSatisfaction',
        'JobInvolvement', 'RelationshipSatisfaction'
    ]
    update_data = {f: request.data[f] for f in allowed_fields if f in request.data}
    if not update_data:
        return Response({"error": "No valid satisfaction fields provided"}, status=400)

    for field, value in update_data.items():
        setattr(employee, field, value)

    # Re-run prediction after satisfaction update
    try:
        from ml.predict import predict_employee
        prob, category = predict_employee(employee)
        employee.attrition_risk = prob
        employee.risk_category = category
    except Exception:
        pass

    employee.save()
    return Response({
        "message": "Employee satisfaction updated successfully",
        "employee": EmployeeSerializer(employee).data
    })


# ─── HR Analytics Endpoints ───────────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def hr_dashboard(request):
    employees = Employee.objects.all()
    total = employees.count()

    dept_stats = list(employees.values('Department').annotate(
        count=Count('id'),
        avg_satisfaction=Avg('JobSatisfaction'),
        avg_income=Avg('MonthlyIncome')
    ))

    age_groups = {
        '20-30': employees.filter(Age__gte=20, Age__lt=30).count(),
        '30-40': employees.filter(Age__gte=30, Age__lt=40).count(),
        '40-50': employees.filter(Age__gte=40, Age__lt=50).count(),
        '50+':   employees.filter(Age__gte=50).count(),
    }

    return Response({
        "total_employees": total,
        "department_stats": dept_stats,
        "age_groups": age_groups,
        "avg_satisfaction": employees.aggregate(Avg('JobSatisfaction'))['JobSatisfaction__avg'],
        "avg_income": employees.aggregate(Avg('MonthlyIncome'))['MonthlyIncome__avg'],
        "high_risk_count": employees.filter(risk_category="High").count(),
        "medium_risk_count": employees.filter(risk_category="Medium").count(),
        "low_risk_count": employees.filter(risk_category="Low").count(),
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def risk_distribution(request):
    data = Employee.objects.values('risk_category').annotate(count=Count('id'))
    return Response(list(data))


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def satisfaction_vs_risk(request):
    employees = Employee.objects.only('JobSatisfaction', 'attrition_risk', 'risk_category')
    data = [{"satisfaction": e.JobSatisfaction, "risk": e.attrition_risk, "category": e.risk_category}
            for e in employees]
    return Response(data)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def attrition_trend(request):
    data = Employee.objects.filter(
        risk_category="High",
        created_at__isnull=False
    ).annotate(
        month=TruncMonth('created_at')
    ).values('month').annotate(count=Count('id')).order_by('month')
    return Response(list(data))


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def department_analytics(request):
    # Single query instead of N×3 queries
    result = list(Employee.objects.values('Department').annotate(
        total=Count('id'),
        high_risk=Count('id', filter=Q(risk_category="High")),
        medium_risk=Count('id', filter=Q(risk_category="Medium")),
        low_risk=Count('id', filter=Q(risk_category="Low")),
        avg_satisfaction=Avg('JobSatisfaction'),
        avg_income=Avg('MonthlyIncome'),
    ))
    return Response(result)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def salary_distribution(request):
    data = list(Employee.objects.values('id', 'full_name', 'MonthlyIncome', 'risk_category')
                .order_by('MonthlyIncome'))
    return Response(data)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def tenure_analysis(request):
    groups = [
        {"range": "0-2 years", "min": 0, "max": 2},
        {"range": "3-5 years", "min": 3, "max": 5},
        {"range": "6-10 years", "min": 6, "max": 10},
        {"range": "10+ years", "min": 11, "max": 100},
    ]
    result = []
    for g in groups:
        qs = Employee.objects.filter(YearsAtCompany__gte=g["min"], YearsAtCompany__lte=g["max"])
        result.append({
            "tenure_range": g["range"],
            "total": qs.count(),
            "high_risk": qs.filter(risk_category="High").count(),
            "avg_risk": qs.aggregate(Avg('attrition_risk'))['attrition_risk__avg'] or 0,
        })
    return Response(result)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def satisfaction_metrics(request):
    metrics = {}
    for field in ['JobSatisfaction', 'WorkLifeBalance', 'EnvironmentSatisfaction', 'RelationshipSatisfaction']:
        metrics[field.lower()] = {
            "average": Employee.objects.aggregate(Avg(field))[f"{field}__avg"],
            "low_count": Employee.objects.filter(**{f"{field}__lte": 2}).count(),
            "high_count": Employee.objects.filter(**{f"{field}__gte": 3}).count(),
        }
    return Response(metrics)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def overtime_analysis(request):
    for_yes = Employee.objects.filter(OverTime="Yes")
    for_no = Employee.objects.filter(OverTime="No")
    return Response({
        "overtime_yes": {
            "total": for_yes.count(),
            "high_risk": for_yes.filter(risk_category="High").count(),
            "avg_risk": for_yes.aggregate(Avg('attrition_risk'))['attrition_risk__avg'] or 0,
            "avg_satisfaction": for_yes.aggregate(Avg('JobSatisfaction'))['JobSatisfaction__avg'] or 0,
        },
        "overtime_no": {
            "total": for_no.count(),
            "high_risk": for_no.filter(risk_category="High").count(),
            "avg_risk": for_no.aggregate(Avg('attrition_risk'))['attrition_risk__avg'] or 0,
            "avg_satisfaction": for_no.aggregate(Avg('JobSatisfaction'))['JobSatisfaction__avg'] or 0,
        },
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def analytics_employee_list(request):
    employees = Employee.objects.select_related('user').all()
    data = [{
        'id': e.id,
        'name': e.full_name or e.user.username,
        'department': e.Department or 'N/A',
        'income': e.MonthlyIncome or 0,
        'satisfaction': e.JobSatisfaction or 0,
        'risk_score': e.attrition_risk or 0,
        'risk': e.risk_category or 'Low',
    } for e in employees]
    return Response(data)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def get_risk_categories(request):
    high = Employee.objects.filter(risk_category="High").select_related('user')
    medium = Employee.objects.filter(risk_category="Medium").select_related('user')
    low = Employee.objects.filter(risk_category="Low").select_related('user')
    return Response({
        "high": EmployeeSerializer(high, many=True).data,
        "medium": EmployeeSerializer(medium, many=True).data,
        "low": EmployeeSerializer(low, many=True).data,
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsHRUser])
def send_risk_alert_email(request):
    from .email_utils import send_risk_employee_alert
    from django.conf import settings as django_settings
    hr_email = request.data.get('hr_email', django_settings.HR_EMAIL)
    try:
        result = send_risk_employee_alert(hr_email)
        if result:
            return Response({"message": f"Alert email sent to {hr_email}"})
        return Response({"message": "No high-risk employees found; no email sent."})
    except Exception as e:
        return Response({"error": "Failed to send email"}, status=500)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def employee_recommendation(request, employee_id):
    try:
        emp = Employee.objects.get(id=employee_id)
    except Employee.DoesNotExist:
        return Response({"error": "Employee not found"}, status=404)

    if getattr(request.user, 'role', '') != 'HR' and emp.user != request.user:
        return Response({"error": "Permission denied"}, status=403)

    from .recommendation_engine import generate_recommendations
    data = generate_recommendations(emp)
    return Response({
        "employee_id": emp.id,
        "employee_name": emp.full_name,
        "risk_score": emp.attrition_risk,
        "risk_category": emp.risk_category,
        "reasons": data["reasons"],
        "recommendations": data["recommendations"],
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def department_recommendation(request, department_name):
    from .recommendation_engine import get_department_recommendations
    return Response(get_department_recommendations(department_name))


# ─── Weekly Review Endpoints ───────────────────────────────────────────────────

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_weekly_review(request):
    serializer = WeeklyReviewCreateSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Weekly review created", "review": serializer.data}, status=201)
    return Response({"error": serializer.errors}, status=400)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def list_weekly_reviews(request):
    reviews = WeeklyReview.objects.select_related('employee', 'reviewed_by').all()
    return Response(WeeklyReviewSerializer(reviews, many=True).data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def employee_weekly_reviews(request, employee_id):
    try:
        employee = Employee.objects.get(id=employee_id)
    except Employee.DoesNotExist:
        return Response({"error": "Employee not found"}, status=404)

    if getattr(request.user, 'role', '') != 'HR' and employee.user != request.user:
        return Response({"error": "Permission denied"}, status=403)

    reviews = WeeklyReview.objects.filter(employee=employee).order_by('-week_start_date')
    return Response(WeeklyReviewSerializer(reviews, many=True).data)


@api_view(['PUT', 'PATCH'])
@permission_classes([IsAuthenticated, IsHRUser])
def update_weekly_review(request, review_id):
    try:
        review = WeeklyReview.objects.get(id=review_id)
    except WeeklyReview.DoesNotExist:
        return Response({"error": "Review not found"}, status=404)
    serializer = WeeklyReviewSerializer(review, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated, IsHRUser])
def delete_weekly_review(request, review_id):
    try:
        WeeklyReview.objects.get(id=review_id).delete()
        return Response({"message": "Review deleted"})
    except WeeklyReview.DoesNotExist:
        return Response({"error": "Review not found"}, status=404)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def weekly_review_analytics(request):
    reviews = WeeklyReview.objects.aggregate(
        avg_performance=Avg('performance_rating'),
        avg_satisfaction=Avg('job_satisfaction'),
        avg_work_life=Avg('work_life_balance'),
        total_reviews=Count('id'),
    )
    return Response(reviews)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsHRUser])
def bulk_create_weekly_reviews(request):
    if not isinstance(request.data, list):
        return Response({"error": "Expected a list of reviews"}, status=400)
    created = []
    errors = []
    for item in request.data:
        s = WeeklyReviewCreateSerializer(data=item)
        if s.is_valid():
            s.save()
            created.append(s.data)
        else:
            errors.append(s.errors)
    return Response({"created": len(created), "errors": errors}, status=201)
