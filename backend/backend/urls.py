from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from backend import views

def api_root(request):
    return JsonResponse({
        'message': 'Employee Attrition Prediction API',
        'endpoints': {
            'users': '/api/users/',
            'employees': '/api/employees/',
            'admin': '/admin/'
        }
    })

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('api/', api_root, name='api_root'),
    path('admin/', admin.site.urls),
    
    # Employee Portal
    path('employee/', views.employee_portal, name='employee_portal'),
    path('employee/login/', views.employee_login, name='employee_login'),
    path('employee/register/', views.employee_register, name='employee_register'),
    path('employee/dashboard/', views.employee_dashboard, name='employee_dashboard'),
    path('employee/submit-review/', views.employee_submit_review, name='employee_submit_review'),
    path('employee/logout/', views.employee_logout, name='employee_logout'),
    
    # HR Dashboard
    path('hr/', views.hr_dashboard, name='hr_dashboard'),
    path('hr/login/', views.hr_login, name='hr_login'),
    path('hr/login-submit/', views.hr_login_submit, name='hr_login_submit'),
    path('hr/employee/<int:employee_id>/', views.hr_employee_details, name='hr_employee_details'),
    path('hr/analytics/', views.hr_analytics_view, name='hr_analytics'),
    
    # API endpoints
    path('api/users/', include('users.urls')),
    path('api/employees/', include('employees.urls')),
    path('api/feedback/', include('feedback.urls')),
]
