from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Avg, Count
from .models import Employee
from .views import IsHRUser


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsHRUser])
def hr_dashboard_api(request):
    """Summary stats for the HR dashboard overview cards."""
    total = Employee.objects.count()
    high_risk = Employee.objects.filter(risk_category="High").count()
    medium_risk = Employee.objects.filter(risk_category="Medium").count()
    low_risk = Employee.objects.filter(risk_category="Low").count()
    avg_satisfaction = Employee.objects.aggregate(
        Avg('JobSatisfaction'))['JobSatisfaction__avg'] or 0
    attrition_rate = (high_risk / total * 100) if total > 0 else 0

    return Response({
        "total_employees": total,
        "high_risk": high_risk,
        "medium_risk": medium_risk,
        "low_risk": low_risk,
        "attrition_rate": round(attrition_rate, 2),
        "avg_satisfaction": round(avg_satisfaction, 2),
    })
