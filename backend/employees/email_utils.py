from django.core.mail import send_mail
from django.conf import settings
from .models import Employee


def send_risk_employee_alert(hr_email):
    """Send email to HR with list of high-risk employees."""
    high_risk_employees = Employee.objects.filter(attrition_risk__gte=0.7).order_by('-attrition_risk')

    if not high_risk_employees.exists():
        return False

    subject = f'⚠️ High Risk Employee Alert — {high_risk_employees.count()} Employees Need Attention'
    lines = ["Dear HR Team,\n\nHigh attrition risk employees requiring attention:\n"]

    for emp in high_risk_employees:
        lines.append(
            f"• {emp.full_name} | {emp.Department} | {emp.JobRole} | "
            f"Risk: {emp.attrition_risk:.1%} ({emp.risk_category})"
        )

    lines.append("\nPlease review the HR Dashboard for detailed information.\n\nHR Analytics System")

    try:
        send_mail(
            subject=subject,
            message="\n".join(lines),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[hr_email],
            fail_silently=False,
        )
        return True
    except Exception:
        return False


def send_weekly_risk_summary(hr_emails):
    """Send weekly summary of all employees categorised by risk level."""
    total = Employee.objects.count()
    if total == 0:
        return False  # Guard against ZeroDivisionError

    low_risk = Employee.objects.filter(attrition_risk__lt=0.3).count()
    medium_risk = Employee.objects.filter(attrition_risk__gte=0.3, attrition_risk__lt=0.7).count()
    high_risk = Employee.objects.filter(attrition_risk__gte=0.7).count()

    subject = '📊 Weekly Employee Attrition Risk Summary'
    message = (
        f"Weekly Summary\n\n"
        f"Total: {total}\n"
        f"Low Risk: {low_risk} ({low_risk / total * 100:.1f}%)\n"
        f"Medium Risk: {medium_risk} ({medium_risk / total * 100:.1f}%)\n"
        f"High Risk: {high_risk} ({high_risk / total * 100:.1f}%)\n\n"
        f"Review the HR Dashboard for details.\n\nHR Analytics System"
    )

    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=hr_emails if isinstance(hr_emails, list) else [hr_emails],
            fail_silently=False,
        )
        return True
    except Exception:
        return False
