import os
import joblib
import numpy as np

# Use absolute path relative to this file — works regardless of working directory
_MODEL_PATH = os.path.join(os.path.dirname(__file__), 'attrition_model.pkl')
model = joblib.load(_MODEL_PATH)


def predict_employee(emp):
    """
    Predict attrition risk for an employee.
    Returns: (probability: float, category: str)
    """
    X = np.array([[
        emp.Age,
        emp.MonthlyIncome,
        emp.YearsAtCompany,
        emp.JobSatisfaction,
        emp.WorkLifeBalance
    ]])

    prob = model.predict_proba(X)[0][1]

    if prob >= 0.7:
        cat = "High"
    elif prob >= 0.3:
        cat = "Medium"
    else:
        cat = "Low"

    return round(float(prob), 3), cat
