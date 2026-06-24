import csv
import os
from django.core.management.base import BaseCommand
from users.models import User
from employees.models import Employee

class Command(BaseCommand):
    help = 'Import employee data from CSV file'

    def add_arguments(self, parser):
        parser.add_argument(
            '--csv-file',
            type=str,
            default='data/Employee-Attrition.csv',
            help='Path to the CSV file'
        )

    def handle(self, *args, **options):
        csv_file = options['csv_file']
        
        if not os.path.exists(csv_file):
            self.stdout.write(
                self.style.ERROR(f'CSV file not found: {csv_file}')
            )
            return

        with open(csv_file, 'r') as file:
            reader = csv.DictReader(file)
            created_count = 0
            
            for row in reader:
                try:
                    # Create or get user
                    username = f"emp_{row['EmployeeNumber']}"
                    user, user_created = User.objects.get_or_create(
                        username=username,
                        defaults={
                            'first_name': f"Employee {row['EmployeeNumber']}",
                            'email': f"{username}@company.com"
                        }
                    )
                    
                    # Create employee if doesn't exist
                    employee, emp_created = Employee.objects.get_or_create(
                        user=user,
                        defaults={
                            'Age': int(row['Age']),
                            'BusinessTravel': row['BusinessTravel'],
                            'DailyRate': int(row['DailyRate']),
                            'Department': row['Department'],
                            'DistanceFromHome': int(row['DistanceFromHome']),
                            'Education': int(row['Education']),
                            'EducationField': row['EducationField'],
                            'EnvironmentSatisfaction': int(row['EnvironmentSatisfaction']),
                            'Gender': row['Gender'],
                            'HourlyRate': int(row['HourlyRate']),
                            'JobInvolvement': int(row['JobInvolvement']),
                            'JobLevel': int(row['JobLevel']),
                            'JobRole': row['JobRole'],
                            'JobSatisfaction': int(row['JobSatisfaction']),
                            'MaritalStatus': row['MaritalStatus'],
                            'MonthlyIncome': int(row['MonthlyIncome']),
                            'MonthlyRate': int(row['MonthlyRate']),
                            'NumCompaniesWorked': int(row['NumCompaniesWorked']),
                            'OverTime': row['OverTime'],
                            'PercentSalaryHike': int(row['PercentSalaryHike']),
                            'PerformanceRating': int(row['PerformanceRating']),
                            'RelationshipSatisfaction': int(row['RelationshipSatisfaction']),
                            'StockOptionLevel': int(row['StockOptionLevel']),
                            'TotalWorkingYears': int(row['TotalWorkingYears']),
                            'TrainingTimesLastYear': int(row['TrainingTimesLastYear']),
                            'WorkLifeBalance': int(row['WorkLifeBalance']),
                            'YearsAtCompany': int(row['YearsAtCompany']),
                            'YearsInCurrentRole': int(row['YearsInCurrentRole']),
                            'YearsSinceLastPromotion': int(row['YearsSinceLastPromotion']),
                            'YearsWithCurrManager': int(row['YearsWithCurrManager']),
                        }
                    )
                    
                    if emp_created:
                        created_count += 1
                        
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(f'Error processing row {row.get("EmployeeNumber", "unknown")}: {e}')
                    )
                    continue

            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully imported {created_count} employees'
                )
            )