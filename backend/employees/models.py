from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator


class Employee(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='employee'
    )

    # Personal Details
    full_name = models.CharField(max_length=200, default='')
    Age = models.IntegerField(default=30)
    address = models.TextField(default='')
    contact_number = models.CharField(max_length=20, default='')
    Gender = models.CharField(max_length=10, choices=[
        ('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')
    ])
    MaritalStatus = models.CharField(max_length=20, choices=[
        ('Single', 'Single'), ('Married', 'Married'), ('Divorced', 'Divorced')
    ])
    DistanceFromHome = models.IntegerField(default=0)

    # Experience & Qualification
    TotalWorkingYears = models.IntegerField(default=0)
    Education = models.IntegerField(choices=[
        (1, 'Below College'), (2, 'College'), (3, 'Bachelor'),
        (4, 'Master'), (5, 'Doctor')
    ], default=3)
    EducationField = models.CharField(max_length=100, choices=[
        ('Life Sciences', 'Life Sciences'), ('Medical', 'Medical'),
        ('Marketing', 'Marketing'), ('Technical Degree', 'Technical Degree'),
        ('Human Resources', 'Human Resources'), ('Other', 'Other')
    ], default='Other')

    # Department & Role
    Department = models.CharField(max_length=100, choices=[
        ('Sales', 'Sales'),
        ('Research & Development', 'Research & Development'),
        ('Human Resources', 'Human Resources')
    ], db_index=True)
    JobRole = models.CharField(max_length=100)
    JobLevel = models.IntegerField(choices=[
        (1, 'Entry Level'), (2, 'Junior'), (3, 'Mid Level'),
        (4, 'Senior'), (5, 'Executive')
    ], default=1)

    # Salary & Benefits
    MonthlyIncome = models.IntegerField(default=0)
    DailyRate = models.IntegerField(default=0)
    HourlyRate = models.IntegerField(default=0)
    MonthlyRate = models.IntegerField(default=0)
    PercentSalaryHike = models.IntegerField(default=0)
    StockOptionLevel = models.IntegerField(choices=[
        (0, 'No Stock Options'), (1, 'Level 1'), (2, 'Level 2'), (3, 'Level 3')
    ], default=0)
    pf_contribution = models.BooleanField(default=True)
    other_expenses = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    cab_providing = models.BooleanField(default=False)

    # Work Experience
    YearsAtCompany = models.IntegerField(default=0)
    YearsInCurrentRole = models.IntegerField(default=0)
    YearsSinceLastPromotion = models.IntegerField(default=0)
    YearsWithCurrManager = models.IntegerField(default=0)
    NumCompaniesWorked = models.IntegerField(default=1)

    # Work Conditions
    BusinessTravel = models.CharField(max_length=50, choices=[
        ('Non-Travel', 'Non-Travel'),
        ('Travel_Rarely', 'Travel Rarely'),
        ('Travel_Frequently', 'Travel Frequently')
    ], default='Non-Travel')
    OverTime = models.BooleanField(default=False)  # Fixed: was CharField 'Yes'/'No'

    # Performance & Satisfaction
    PerformanceRating = models.IntegerField(choices=[
        (1, 'Low'), (2, 'Good'), (3, 'Excellent'), (4, 'Outstanding')
    ], default=3)
    JobSatisfaction = models.IntegerField(choices=[
        (1, 'Low'), (2, 'Medium'), (3, 'High'), (4, 'Very High')
    ], default=3)
    EnvironmentSatisfaction = models.IntegerField(choices=[
        (1, 'Low'), (2, 'Medium'), (3, 'High'), (4, 'Very High')
    ], default=3)
    JobInvolvement = models.IntegerField(choices=[
        (1, 'Low'), (2, 'Medium'), (3, 'High'), (4, 'Very High')
    ], default=3)
    RelationshipSatisfaction = models.IntegerField(choices=[
        (1, 'Low'), (2, 'Medium'), (3, 'High'), (4, 'Very High')
    ], default=3)
    WorkLifeBalance = models.IntegerField(choices=[
        (1, 'Bad'), (2, 'Good'), (3, 'Better'), (4, 'Best')
    ], default=3)

    TrainingTimesLastYear = models.IntegerField(default=0)

    # ML Prediction Results
    attrition_risk = models.FloatField(default=0.0, db_index=True)
    risk_category = models.CharField(max_length=20, default="Low", db_index=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)

    def __str__(self):
        return f"{self.full_name} ({self.user.username})"

    class Meta:
        ordering = ['full_name']
        indexes = [
            models.Index(fields=['Department']),
            models.Index(fields=['risk_category']),
            models.Index(fields=['attrition_risk']),
            models.Index(fields=['created_at']),
        ]


class WeeklyReview(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='weekly_reviews')
    week_start_date = models.DateField()
    week_end_date = models.DateField()

    # Performance
    performance_rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    productivity_rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    quality_rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    teamwork_rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])

    # Satisfaction
    job_satisfaction = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    environment_satisfaction = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    work_life_balance = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    manager_satisfaction = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])

    attrition_risk_level = models.CharField(max_length=20, choices=[
        ('Low', 'Low Risk'), ('Medium', 'Medium Risk'),
        ('High', 'High Risk'), ('Critical', 'Critical Risk')
    ], default='Low')
    considering_leaving = models.BooleanField(default=False)

    employee_comments = models.TextField(blank=True)
    manager_comments = models.TextField(blank=True)
    hr_comments = models.TextField(blank=True)
    goals_achieved = models.TextField(blank=True)
    challenges_faced = models.TextField(blank=True)
    support_needed = models.TextField(blank=True)

    is_completed = models.BooleanField(default=False)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def overall_rating(self):
        return (self.performance_rating + self.productivity_rating +
                self.quality_rating + self.teamwork_rating) / 4

    @property
    def overall_satisfaction(self):
        return (self.job_satisfaction + self.environment_satisfaction +
                self.work_life_balance + self.manager_satisfaction) / 4

    def __str__(self):
        return f"{self.employee.full_name} — {self.week_start_date}"

    class Meta:
        ordering = ['-week_start_date']
        unique_together = ['employee', 'week_start_date']
