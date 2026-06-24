def generate_recommendations(employee):
    """Generate personalized recommendations based on employee data"""
    recommendations = []
    reasons = []
    
    # Job Satisfaction Check
    if employee.JobSatisfaction <= 2:
        reasons.append("Low Job Satisfaction")
        recommendations.append("Conduct 1:1 meeting to understand concerns")
        recommendations.append("Identify work-related issues")
        recommendations.append("Provide recognition and appreciation")
    
    # Work-Life Balance Check
    if employee.WorkLifeBalance <= 2:
        reasons.append("Poor Work-Life Balance")
        recommendations.append("Offer flexible working hours")
        recommendations.append("Reduce workload or redistribute tasks")
        recommendations.append("Encourage taking leave")
    
    # Salary Check
    if employee.MonthlyIncome < 30000:
        reasons.append("Salary below company average")
        recommendations.append("Conduct salary review")
        recommendations.append("Consider compensation adjustment")
        recommendations.append("Review market rates")
    
    # New Employee Risk
    if employee.YearsAtCompany < 2 and employee.risk_category == "High":
        reasons.append("New employee with high attrition risk")
        recommendations.append("Assign experienced mentor")
        recommendations.append("Provide comprehensive training program")
        recommendations.append("Regular check-ins and feedback")
    
    # Environment Satisfaction
    if employee.EnvironmentSatisfaction <= 2:
        reasons.append("Low environment satisfaction")
        recommendations.append("Improve workplace conditions")
        recommendations.append("Address team dynamics")
        recommendations.append("Enhance office facilities")
    
    # Performance Issues
    if employee.PerformanceRating <= 1:
        reasons.append("Low performance rating")
        recommendations.append("Performance improvement plan")
        recommendations.append("Additional training and support")
        recommendations.append("Clear goal setting")
    
    # High Risk General
    if employee.attrition_risk > 0.7:
        reasons.append("Very high attrition risk score")
        recommendations.append("Immediate HR intervention required")
        recommendations.append("Schedule urgent meeting with employee")
        recommendations.append("Develop retention strategy")
    
    return {
        "reasons": reasons if reasons else ["Employee appears satisfied"],
        "recommendations": recommendations if recommendations else ["Continue regular check-ins", "Maintain current support level"]
    }


def get_department_recommendations(department_name):
    """Get recommendations for a specific department"""
    from .models import Employee
    from django.db.models import Avg
    
    employees = Employee.objects.filter(Department=department_name)
    
    if not employees.exists():
        return {
            "department": department_name,
            "total_employees": 0,
            "recommendations": ["No employees found in this department"]
        }
    
    avg_satisfaction = employees.aggregate(Avg('JobSatisfaction'))['JobSatisfaction__avg'] or 0
    avg_work_life_balance = employees.aggregate(Avg('WorkLifeBalance'))['WorkLifeBalance__avg'] or 0
    high_risk_count = employees.filter(risk_category="High").count()
    
    recommendations = []
    
    if avg_satisfaction <= 2:
        recommendations.append("Department-wide satisfaction is low - conduct team survey")
        recommendations.append("Review team dynamics and management practices")
    
    if avg_work_life_balance <= 2:
        recommendations.append("Work-life balance issues in department - review workload")
        recommendations.append("Consider flexible work arrangements")
    
    if high_risk_count > employees.count() * 0.3:
        recommendations.append("High attrition risk in department - immediate action needed")
        recommendations.append("Conduct retention interviews with at-risk employees")
    
    if not recommendations:
        recommendations.append("Department appears to be performing well")
        recommendations.append("Continue monitoring satisfaction metrics")
    
    return {
        "department": department_name,
        "total_employees": employees.count(),
        "avg_satisfaction": round(avg_satisfaction, 2),
        "avg_work_life_balance": round(avg_work_life_balance, 2),
        "high_risk_employees": high_risk_count,
        "recommendations": recommendations
    }
