from rest_framework import serializers
from .models import WeeklyFeedback

class WeeklyFeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = WeeklyFeedback
        fields = '__all__'