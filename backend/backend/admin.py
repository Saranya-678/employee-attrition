from django.contrib import admin
from django.conf import settings
from django.views.decorators.cache import never_cache
from django.utils.decorators import method_decorator
from django.utils.html import format_html

# Customize admin site
class CustomAdminSite(admin.AdminSite):
    site_header = getattr(settings, 'ADMIN_SITE_HEADER', 'HR Admin Portal')
    site_title = getattr(settings, 'ADMIN_SITE_TITLE', 'Employee Attrition System')
    index_title = getattr(settings, 'ADMIN_INDEX_TITLE', 'Welcome to HR Admin Portal')
    
    @method_decorator(never_cache)
    def index(self, request, extra_context=None):
        from employees.models import Employee
        
        extra_context = extra_context or {}
        
        try:
            # Get employee statistics
            total_employees = Employee.objects.count()
            high_risk_count = Employee.objects.filter(risk_category='High').count()
            medium_risk_count = Employee.objects.filter(risk_category='Medium').count()
            low_risk_count = Employee.objects.filter(risk_category='Low').count()
            
            extra_context.update({
                'total_employees': total_employees,
                'high_risk_count': high_risk_count,
                'medium_risk_count': medium_risk_count,
                'low_risk_count': low_risk_count,
            })
        except Exception as e:
            extra_context.update({
                'total_employees': 0,
                'high_risk_count': 0,
                'medium_risk_count': 0,
                'low_risk_count': 0,
            })
        
        return super().index(request, extra_context=extra_context)

# Create custom admin site instance
custom_admin_site = CustomAdminSite()

# Now import models after admin site is created
from employees.models import Employee, WeeklyReview
from users.models import User

# Register Employee model
class EmployeeAdmin(admin.ModelAdmin):
    list_display = [
        'get_employee_name', 'Age', 'Department', 'JobRole', 
        'MonthlyIncome', 'get_attrition_risk', 'get_risk_category'
    ]
    
    list_filter = [
        'Department', 'JobRole', 'risk_category', 
        'Gender', 'MaritalStatus', 'OverTime', 'BusinessTravel',
        'Education', 'JobLevel', 'PerformanceRating'
    ]
    
    search_fields = [
        'user__username', 'user__first_name', 'user__last_name', 
        'JobRole', 'Department', 'user__email'
    ]
    
    readonly_fields = ['attrition_risk', 'risk_category', 'get_employee_info']
    
    fieldsets = (
        ('Employee Information', {
            'fields': ('user', 'get_employee_info')
        }),
        ('Personal Details', {
            'fields': ('Age', 'Gender', 'MaritalStatus', 'DistanceFromHome')
        }),
        ('Employment Details', {
            'fields': (
                'Department', 'JobRole', 'JobLevel', 'BusinessTravel',
                'MonthlyIncome', 'DailyRate', 'HourlyRate', 'MonthlyRate',
                'YearsAtCompany', 'YearsInCurrentRole', 'YearsSinceLastPromotion',
                'YearsWithCurrManager', 'TotalWorkingYears', 'NumCompaniesWorked'
            )
        }),
        ('Education & Training', {
            'fields': ('Education', 'EducationField', 'TrainingTimesLastYear')
        }),
        ('Performance & Satisfaction', {
            'fields': (
                'PerformanceRating', 'PercentSalaryHike', 'StockOptionLevel',
                'JobSatisfaction', 'EnvironmentSatisfaction', 'WorkLifeBalance',
                'JobInvolvement', 'RelationshipSatisfaction', 'OverTime'
            )
        }),
        ('Attrition Prediction', {
            'fields': ('attrition_risk', 'risk_category'),
            'classes': ('collapse',)
        })
    )
    
    def get_employee_name(self, obj):
        return f"{obj.user.username} ({obj.user.email})"
    get_employee_name.short_description = 'Employee'
    get_employee_name.admin_order_field = 'user__username'
    
    def get_employee_info(self, obj):
        role = obj.user.get_role_display() if hasattr(obj.user, 'get_role_display') else getattr(obj.user, 'role', 'N/A')
        return format_html(
            '<strong>Username:</strong> {}<br><strong>Email:</strong> {}<br><strong>Role:</strong> {}',
            obj.user.username,
            obj.user.email,
            role
        )
    get_employee_info.short_description = 'User Details'
    
    def get_attrition_risk(self, obj):
        risk = obj.attrition_risk
        if risk > 0.7:
            color = 'red'
        elif risk > 0.4:
            color = 'orange'
        else:
            color = 'green'
        risk_percent = risk * 100
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color, f'{risk_percent:.1f}%'
        )
    get_attrition_risk.short_description = 'Attrition Risk'
    get_attrition_risk.admin_order_field = 'attrition_risk'
    
    def get_risk_category(self, obj):
        category = obj.risk_category
        colors = {
            'Low': 'green',
            'Medium': 'orange', 
            'High': 'red'
        }
        color = colors.get(category, 'black')
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color, category
        )
    get_risk_category.short_description = 'Risk Category'
    get_risk_category.admin_order_field = 'risk_category'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')

custom_admin_site.register(Employee, EmployeeAdmin)

# Register WeeklyReview model
class WeeklyReviewAdmin(admin.ModelAdmin):
    list_display = [
        'get_employee_name', 'week_start_date', 'week_end_date',
        'get_overall_rating', 'get_overall_satisfaction', 
        'get_attrition_risk_level', 'is_completed'
    ]
    
    list_filter = [
        'week_start_date', 'attrition_risk_level', 'is_completed',
        'considering_leaving', 'employee__Department', 'employee__JobRole'
    ]
    
    search_fields = [
        'employee__user__username', 'employee__user__first_name', 
        'employee__user__last_name', 'employee__JobRole'
    ]
    
    readonly_fields = ['overall_rating', 'overall_satisfaction', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Review Information', {
            'fields': ('employee', 'week_start_date', 'week_end_date', 'reviewed_by')
        }),
        ('Performance Ratings', {
            'fields': (
                'performance_rating', 'productivity_rating', 
                'quality_rating', 'teamwork_rating', 'overall_rating'
            )
        }),
        ('Satisfaction Metrics', {
            'fields': (
                'job_satisfaction', 'environment_satisfaction',
                'work_life_balance', 'manager_satisfaction', 'overall_satisfaction'
            )
        }),
        ('Attrition Risk Assessment', {
            'fields': ('attrition_risk_level', 'considering_leaving')
        }),
        ('Comments & Feedback', {
            'fields': ('employee_comments', 'manager_comments', 'hr_comments'),
            'classes': ('collapse',)
        }),
        ('Goals & Development', {
            'fields': ('goals_achieved', 'challenges_faced', 'support_needed'),
            'classes': ('collapse',)
        }),
        ('Review Status', {
            'fields': ('is_completed', 'created_at', 'updated_at')
        })
    )
    
    def get_employee_name(self, obj):
        return f"{obj.employee.full_name} ({obj.employee.user.username})"
    get_employee_name.short_description = 'Employee'
    get_employee_name.admin_order_field = 'employee__full_name'
    
    def get_overall_rating(self, obj):
        rating = obj.overall_rating
        if rating >= 4:
            color = 'green'
        elif rating >= 3:
            color = 'orange'
        else:
            color = 'red'
        rating_text = f'{rating:.1f}/5'
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color, rating_text
        )
    get_overall_rating.short_description = 'Overall Rating'
    
    def get_overall_satisfaction(self, obj):
        satisfaction = obj.overall_satisfaction
        if satisfaction >= 4:
            color = 'green'
        elif satisfaction >= 3:
            color = 'orange'
        else:
            color = 'red'
        satisfaction_text = f'{satisfaction:.1f}/5'
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color, satisfaction_text
        )
    get_overall_satisfaction.short_description = 'Overall Satisfaction'
    
    def get_attrition_risk_level(self, obj):
        risk = obj.attrition_risk_level
        colors = {
            'Low': 'green',
            'Medium': 'orange',
            'High': 'red',
            'Critical': 'darkred'
        }
        color = colors.get(risk, 'black')
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color, risk
        )
    get_attrition_risk_level.short_description = 'Risk Level'
    get_attrition_risk_level.admin_order_field = 'attrition_risk_level'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('employee__user', 'reviewed_by')
    
    actions = ['mark_as_completed', 'mark_as_incomplete']
    
    def mark_as_completed(self, request, queryset):
        updated = queryset.update(is_completed=True)
        self.message_user(request, f'{updated} reviews marked as completed.')
    mark_as_completed.short_description = "Mark selected reviews as completed"
    
    def mark_as_incomplete(self, request, queryset):
        updated = queryset.update(is_completed=False)
        self.message_user(request, f'{updated} reviews marked as incomplete.')
    mark_as_incomplete.short_description = "Mark selected reviews as incomplete"

custom_admin_site.register(WeeklyReview, WeeklyReviewAdmin)
