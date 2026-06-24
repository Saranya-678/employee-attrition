from django.urls import path
from .views import submit_feedback, get_user_feedback

urlpatterns = [
    path('submit/', submit_feedback),
    path('user/<int:user_id>/', get_user_feedback),
]