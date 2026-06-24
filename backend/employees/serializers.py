from rest_framework import serializers
from .models import Employee, WeeklyReview
from users.models import User

class EmployeeSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = Employee
        fields = [
            # User info
            'id', 'username', 'email',
            
            # Personal Details
            'full_name', 'Age', 'address', 'contact_number', 'Gender', 
            'MaritalStatus', 'DistanceFromHome', 'TotalWorkingYears',
            'Education', 'EducationField',
            
            # Company Related Details
            'Department', 'JobRole', 'JobLevel', 'MonthlyIncome', 
            'DailyRate', 'HourlyRate', 'MonthlyRate', 'PercentSalaryHike',
            'StockOptionLevel', 'pf_contribution', 'other_expenses', 'cab_providing',
            'YearsAtCompany', 'YearsInCurrentRole', 'YearsSinceLastPromotion',
            'YearsWithCurrManager', 'NumCompaniesWorked', 'BusinessTravel', 'OverTime',
            
            # Performance & Satisfaction
            'PerformanceRating', 'JobSatisfaction', 'EnvironmentSatisfaction',
            'JobInvolvement', 'RelationshipSatisfaction', 'WorkLifeBalance',
            'TrainingTimesLastYear',
            
            # ML Results
            'attrition_risk', 'risk_category',
            
            # Timestamps
            'created_at', 'updated_at'
        ]
        read_only_fields = ['attrition_risk', 'risk_category', 'created_at', 'updated_at']

class EmployeeCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating new employees"""
    username = serializers.CharField(write_only=True)
    email = serializers.EmailField(write_only=True)
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = Employee
        fields = [
            # User creation fields
            'username', 'email', 'password',
            
            # Personal Details
            'full_name', 'Age', 'address', 'contact_number', 'Gender', 
            'MaritalStatus', 'DistanceFromHome', 'TotalWorkingYears',
            'Education', 'EducationField',
            
            # Company Related Details
            'Department', 'JobRole', 'JobLevel', 'MonthlyIncome', 
            'DailyRate', 'HourlyRate', 'MonthlyRate', 'PercentSalaryHike',
            'StockOptionLevel', 'pf_contribution', 'other_expenses', 'cab_providing',
            'YearsAtCompany', 'YearsInCurrentRole', 'YearsSinceLastPromotion',
            'YearsWithCurrManager', 'NumCompaniesWorked', 'BusinessTravel', 'OverTime',
            
            # Performance & Satisfaction
            'PerformanceRating', 'JobSatisfaction', 'EnvironmentSatisfaction',
            'JobInvolvement', 'RelationshipSatisfaction', 'WorkLifeBalance',
            'TrainingTimesLastYear'
        ]
    
    def create(self, validated_data):
        # Remove user creation fields - use the logged-in user instead
        validated_data.pop('username', None)
        validated_data.pop('email', None)
        validated_data.pop('password', None)
        
        # Get the logged-in user from context
        request = self.context.get('request')
        user = request.user
        
        # Create employee with the logged-in user
        employee = Employee.objects.create(user=user, **validated_data)
        return employee

class WeeklyReviewSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source='employee.full_name', read_only=True)
    employee_id = serializers.CharField(source='employee.id', read_only=True)
    reviewed_by_name = serializers.CharField(source='reviewed_by.username', read_only=True)
    overall_rating = serializers.ReadOnlyField()
    overall_satisfaction = serializers.ReadOnlyField()
    
    class Meta:
        model = WeeklyReview
        fields = [
            'id', 'employee', 'employee_name', 'employee_id',
            
            # Review Period
            'week_start_date', 'week_end_date',
            
            # Performance Ratings
            'performance_rating', 'productivity_rating', 'quality_rating', 'teamwork_rating',
            
            # Satisfaction Metrics
            'job_satisfaction', 'environment_satisfaction', 'work_life_balance', 'manager_satisfaction',
            
            # Attrition Risk
            'attrition_risk_level', 'considering_leaving',
            
            # Comments
            'employee_comments', 'manager_comments', 'hr_comments',
            
            # Goals and Achievements
            'goals_achieved', 'challenges_faced', 'support_needed',
            
            # Review Status
            'is_completed', 'reviewed_by', 'reviewed_by_name',
            
            # Calculated Fields
            'overall_rating', 'overall_satisfaction',
            
            # Timestamps
            'created_at', 'updated_at'
        ]
        read_only_fields = ['overall_rating', 'overall_satisfaction', 'created_at', 'updated_at']

class WeeklyReviewCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating weekly reviews"""
    
    class Meta:
        model = WeeklyReview
        fields = [
            'employee', 'week_start_date', 'week_end_date',
            'performance_rating', 'productivity_rating', 'quality_rating', 'teamwork_rating',
            'job_satisfaction', 'environment_satisfaction', 'work_life_balance', 'manager_satisfaction',
            'attrition_risk_level', 'considering_leaving',
            'employee_comments', 'manager_comments', 'hr_comments',
            'goals_achieved', 'challenges_faced', 'support_needed',
            'is_completed', 'reviewed_by'
        ]

class EmployeeWithReviewsSerializer(serializers.ModelSerializer):
    """Employee serializer that includes recent weekly reviews"""
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)
    recent_reviews = WeeklyReviewSerializer(source='weekly_reviews', many=True, read_only=True)
    latest_review = serializers.SerializerMethodField()
    
    class Meta:
        model = Employee
        fields = [
            # User info
            'id', 'username', 'email',
            
            # Personal Details
            'full_name', 'Age', 'address', 'contact_number', 'Gender', 
            'MaritalStatus', 'DistanceFromHome', 'TotalWorkingYears',
            'Education', 'EducationField',
            
            # Company Related Details
            'Department', 'JobRole', 'JobLevel', 'MonthlyIncome', 
            'DailyRate', 'HourlyRate', 'MonthlyRate', 'PercentSalaryHike',
            'StockOptionLevel', 'pf_contribution', 'other_expenses', 'cab_providing',
            'YearsAtCompany', 'YearsInCurrentRole', 'YearsSinceLastPromotion',
            'YearsWithCurrManager', 'NumCompaniesWorked', 'BusinessTravel', 'OverTime',
            
            # Performance & Satisfaction
            'PerformanceRating', 'JobSatisfaction', 'EnvironmentSatisfaction',
            'JobInvolvement', 'RelationshipSatisfaction', 'WorkLifeBalance',
            'TrainingTimesLastYear',
            
            # ML Results
            'attrition_risk', 'risk_category',
            
            # Reviews
            'recent_reviews', 'latest_review',
            
            # Timestamps
            'created_at', 'updated_at'
        ]
        read_only_fields = ['attrition_risk', 'risk_category', 'created_at', 'updated_at', 'recent_reviews', 'latest_review']
    
    def get_latest_review(self, obj):
        latest = obj.weekly_reviews.first()
        if latest:
            return WeeklyReviewSerializer(latest).data
        return None