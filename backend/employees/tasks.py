from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from .models import Employee, WeeklyReview
from datetime import datetime, timedelta

@shared_task
def send_weekly_email():
    """
    Send weekly email report to HR with employee attrition summary
    """
    try:
        # Get this week's data
        today = datetime.now().date()
        week_start = today - timedelta(days=today.weekday())
        week_end = week_start + timedelta(days=6)
        
        # Get statistics
        total_employees = Employee.objects.count()
        high_risk = Employee.objects.filter(risk_category='High').count()
        medium_risk = Employee.objects.filter(risk_category='Medium').count()
        low_risk = Employee.objects.filter(risk_category='Low').count()
        
        # Get weekly reviews
        weekly_reviews = WeeklyReview.objects.filter(
            week_start_date__gte=week_start,
            week_end_date__lte=week_end
        ).count()
        
        # Prepare email content
        subject = f'Weekly HR Report - {week_start} to {week_end}'
        
        html_message = f"""
        <html>
            <head>
                <style>
                    body {{ font-family: Arial, sans-serif; }}
                    .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                    .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 8px; }}
                    .stats {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 15px; margin: 20px 0; }}
                    .stat-box {{ background: #f5f5f5; padding: 15px; border-radius: 8px; border-left: 4px solid #667eea; }}
                    .stat-label {{ font-size: 12px; color: #999; text-transform: uppercase; }}
                    .stat-value {{ font-size: 28px; font-weight: bold; color: #333; }}
                    .high-risk {{ border-left-color: #f44336; }}
                    .medium-risk {{ border-left-color: #ff9800; }}
                    .low-risk {{ border-left-color: #4caf50; }}
                    .footer {{ text-align: center; margin-top: 30px; color: #999; font-size: 12px; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h1>📊 Weekly HR Report</h1>
                        <p>Week of {week_start} to {week_end}</p>
                    </div>
                    
                    <div class="stats">
                        <div class="stat-box">
                            <div class="stat-label">Total Employees</div>
                            <div class="stat-value">{total_employees}</div>
                        </div>
                        <div class="stat-box high-risk">
                            <div class="stat-label">High Risk</div>
                            <div class="stat-value">{high_risk}</div>
                        </div>
                        <div class="stat-box medium-risk">
                            <div class="stat-label">Medium Risk</div>
                            <div class="stat-value">{medium_risk}</div>
                        </div>
                        <div class="stat-box low-risk">
                            <div class="stat-label">Low Risk</div>
                            <div class="stat-value">{low_risk}</div>
                        </div>
                    </div>
                    
                    <div style="background: #f9f9f9; padding: 15px; border-radius: 8px; margin: 20px 0;">
                        <h3>Weekly Summary</h3>
                        <ul>
                            <li>Total Employees: <strong>{total_employees}</strong></li>
                            <li>High Risk Employees: <strong>{high_risk}</strong></li>
                            <li>Medium Risk Employees: <strong>{medium_risk}</strong></li>
                            <li>Low Risk Employees: <strong>{low_risk}</strong></li>
                            <li>Weekly Reviews Completed: <strong>{weekly_reviews}</strong></li>
                        </ul>
                    </div>
                    
                    <div class="footer">
                        <p>This is an automated weekly report from the Employee Attrition System</p>
                        <p>&copy; 2026 HR Admin Portal. All rights reserved.</p>
                    </div>
                </div>
            </body>
        </html>
        """
        
        # Send email
        send_mail(
            subject=subject,
            message=f'Weekly HR Report - {week_start} to {week_end}',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=['approtechcse@gmail.com'],
            html_message=html_message,
            fail_silently=False,
        )
        
        return f'Weekly email sent successfully to approtechcse@gmail.com'
    
    except Exception as e:
        return f'Error sending weekly email: {str(e)}'
