from django.urls import path
from .views import (
    add_employee, 
    list_employees, 
    check_employee_profile,
    hr_dashboard,
    employee_details,
    search_employees,
    update_employee_satisfaction,
    send_risk_alert_email,
    get_risk_categories,
    # Weekly Review views
    create_weekly_review,
    list_weekly_reviews,
    employee_weekly_reviews,
    update_weekly_review,
    delete_weekly_review,
    weekly_review_analytics,
    bulk_create_weekly_reviews,
    # Advanced Analytics views
    risk_distribution,
    satisfaction_vs_risk,
    attrition_trend,
    department_analytics,
    employee_recommendation,
    department_recommendation,
    salary_distribution,
    tenure_analysis,
    satisfaction_metrics,
    overtime_analysis,
    analytics_employee_list,
)
from .api_views import hr_dashboard_api

urlpatterns = [
    # Employee management
    path('hr-dashboard/', hr_dashboard_api, name='hr_dashboard_api'),
    path('add/', add_employee, name='add_employee'),
    path('list/', list_employees, name='list_employees'),
    path('check/<int:user_id>/', check_employee_profile, name='check_employee_profile'),
    # path('hr-dashboard/', hr_dashboard, name='hr_dashboard'),  # Using web interface instead
    path('details/<int:employee_id>/', employee_details, name='employee_details'),
    path('<int:id>/', employee_details, name='employee_detail'),  # Alias for compatibility
    path('search/', search_employees, name='search_employees'),
    path('update/<int:employee_id>/', update_employee_satisfaction, name='update_employee_satisfaction'),
    
    # Risk Management & Email
    path('send-risk-alert/', send_risk_alert_email, name='send_risk_alert_email'),
    path('risk-categories/', get_risk_categories, name='get_risk_categories'),
    
    # Advanced Analytics
    path('risk-distribution/', risk_distribution, name='risk_distribution'),
    path('satisfaction-risk/', satisfaction_vs_risk, name='satisfaction_vs_risk'),
    path('attrition-trend/', attrition_trend, name='attrition_trend'),
    path('department-analytics/', department_analytics, name='department_analytics'),
    path('salary-distribution/', salary_distribution, name='salary_distribution'),
    path('tenure-analysis/', tenure_analysis, name='tenure_analysis'),
    path('satisfaction-metrics/', satisfaction_metrics, name='satisfaction_metrics'),
    path('overtime-analysis/', overtime_analysis, name='overtime_analysis'),
    path('analytics-list/', analytics_employee_list, name='analytics_employee_list'),
    
    # Recommendations
    path('<int:employee_id>/recommendation/', employee_recommendation, name='employee_recommendation'),
    path('department/<str:department_name>/recommendation/', department_recommendation, name='department_recommendation'),
    
    # Weekly Reviews
    path('reviews/create/', create_weekly_review, name='create_weekly_review'),
    path('reviews/list/', list_weekly_reviews, name='list_weekly_reviews'),
    path('reviews/employee/<int:employee_id>/', employee_weekly_reviews, name='employee_weekly_reviews'),
    path('reviews/update/<int:review_id>/', update_weekly_review, name='update_weekly_review'),
    path('reviews/delete/<int:review_id>/', delete_weekly_review, name='delete_weekly_review'),
    path('reviews/analytics/', weekly_review_analytics, name='weekly_review_analytics'),
    path('reviews/bulk-create/', bulk_create_weekly_reviews, name='bulk_create_weekly_reviews'),
]
