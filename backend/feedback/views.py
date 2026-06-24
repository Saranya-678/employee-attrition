from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from datetime import date, timedelta
from .models import WeeklyFeedback
from .serializers import WeeklyFeedbackSerializer


def _get_current_saturday():
    """Return the Saturday of the current week (Mon-based). Fixed calculation."""
    today = date.today()
    # weekday(): 0=Mon, 5=Sat, 6=Sun
    days_since_saturday = (today.weekday() - 5) % 7
    return today - timedelta(days=days_since_saturday)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def submit_feedback(request):
    try:
        saturday = _get_current_saturday()

        if WeeklyFeedback.objects.filter(user=request.user, week_date=saturday).exists():
            return Response({"error": "Feedback already submitted for this week"}, status=400)

        feedback_data = request.data.copy()
        feedback_data['user'] = request.user.id
        feedback_data['week_date'] = saturday.isoformat()

        serializer = WeeklyFeedbackSerializer(data=feedback_data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Feedback submitted successfully"})
        return Response({"error": "Invalid data", "details": serializer.errors}, status=400)

    except Exception as e:
        return Response({"error": "Internal server error"}, status=500)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_feedback(request, user_id):
    # Employees can only see their own feedback
    if request.user.id != user_id and getattr(request.user, 'role', '') != 'HR':
        return Response({"error": "Permission denied"}, status=403)
    feedback = WeeklyFeedback.objects.filter(user_id=user_id).order_by('-week_date')
    return Response(WeeklyFeedbackSerializer(feedback, many=True).data)
