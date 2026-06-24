from django.db import models
from users.models import User

class WeeklyFeedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    week_date = models.DateField(help_text="The Saturday of the week")
    
    # 3. WEEKLY REVIEW DETAILS
    # Performance Ratings (1-5 scale)
    overall_rating = models.IntegerField(choices=[
        (1, 'Poor'), (2, 'Below Average'), (3, 'Average'), 
        (4, 'Good'), (5, 'Excellent')
    ], help_text="Overall performance rating for the week")
    
    productivity_rating = models.IntegerField(choices=[
        (1, 'Very Low'), (2, 'Low'), (3, 'Average'), 
        (4, 'High'), (5, 'Very High')
    ], help_text="Productivity level during the week")
    
    quality_rating = models.IntegerField(choices=[
        (1, 'Poor'), (2, 'Below Average'), (3, 'Average'), 
        (4, 'Good'), (5, 'Excellent')
    ], help_text="Quality of work delivered")
    
    # Satisfaction Metrics
    job_satisfaction = models.IntegerField(choices=[
        (1, 'Very Dissatisfied'), (2, 'Dissatisfied'), (3, 'Neutral'), 
        (4, 'Satisfied'), (5, 'Very Satisfied')
    ])
    
    EnvironmentSatisfaction = models.IntegerField(choices=[
        (1, 'Very Poor'), (2, 'Poor'), (3, 'Average'), 
        (4, 'Good'), (5, 'Excellent')
    ], default=3, help_text="Work environment satisfaction")
    
    work_life_balance = models.IntegerField(choices=[
        (1, 'Very Poor'), (2, 'Poor'), (3, 'Average'), 
        (4, 'Good'), (5, 'Excellent')
    ])
    
    workload = models.IntegerField(choices=[
        (1, 'Very Light'), (2, 'Light'), (3, 'Moderate'), 
        (4, 'Heavy'), (5, 'Very Heavy')
    ], help_text="Workload intensity during the week")
    
    management_support = models.IntegerField(choices=[
        (1, 'Very Poor'), (2, 'Poor'), (3, 'Average'), 
        (4, 'Good'), (5, 'Excellent')
    ], help_text="Support received from management")
    
    career_development = models.IntegerField(choices=[
        (1, 'Very Poor'), (2, 'Poor'), (3, 'Average'), 
        (4, 'Good'), (5, 'Excellent')
    ], help_text="Career development opportunities")
    
    team_collaboration = models.IntegerField(choices=[
        (1, 'Very Poor'), (2, 'Poor'), (3, 'Average'), 
        (4, 'Good'), (5, 'Excellent')
    ], help_text="Team collaboration and communication")
    
    # Stress and Wellness
    stress_level = models.IntegerField(choices=[
        (1, 'Very Low'), (2, 'Low'), (3, 'Moderate'), 
        (4, 'High'), (5, 'Very High')
    ], help_text="Stress level experienced during the week")
    
    wellness_score = models.IntegerField(choices=[
        (1, 'Very Poor'), (2, 'Poor'), (3, 'Average'), 
        (4, 'Good'), (5, 'Excellent')
    ], help_text="Overall wellness and mental health")
    
    # Attrition Risk Indicators
    Attrition = models.CharField(max_length=10, choices=[
        ('Low', 'Low Risk'),
        ('Medium', 'Medium Risk'), 
        ('High', 'High Risk')
    ], default='Low', help_text="Attrition risk assessment for the week")
    
    considering_leaving = models.BooleanField(default=False, help_text="Employee considering leaving")
    
    # Feedback and Comments
    comments = models.TextField(blank=True, help_text="Additional comments and feedback")
    manager_comments = models.TextField(blank=True, help_text="Manager's comments on performance")
    
    # Goals and Achievements
    goals_achieved = models.TextField(blank=True, help_text="Goals achieved during the week")
    challenges_faced = models.TextField(blank=True, help_text="Challenges faced during the week")
    support_needed = models.TextField(blank=True, help_text="Support needed from management")
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['user', 'week_date']  # One feedback per user per week
        ordering = ['-week_date', 'user__username']

    def __str__(self):
        return f"{self.user.username} - Week of {self.week_date} (Rating: {self.overall_rating}/5)"
    
    @property
    def average_satisfaction(self):
        """Calculate average satisfaction score"""
        satisfactions = [
            self.job_satisfaction,
            self.EnvironmentSatisfaction,
            self.work_life_balance,
            self.management_support,
            self.career_development,
            self.team_collaboration
        ]
        return sum(satisfactions) / len(satisfactions)
    
    @property
    def risk_score(self):
        """Calculate risk score based on various factors"""
        # Lower satisfaction and higher stress = higher risk
        satisfaction_avg = self.average_satisfaction
        risk_factors = (5 - satisfaction_avg) + (self.stress_level - 1) + (5 - self.wellness_score)
        return min(risk_factors / 3, 5)  # Normalize to 1-5 scale