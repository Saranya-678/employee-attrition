from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from users.models import User
from employees.models import Employee, WeeklyReview


class Command(BaseCommand):
    help = 'Set up HR group with appropriate permissions'

    def handle(self, *args, **kwargs):
        # Create or get HR group
        hr_group, created = Group.objects.get_or_create(name='HR')
        
        if created:
            self.stdout.write(self.style.SUCCESS('Created HR group'))
        else:
            self.stdout.write('HR group already exists')
        
        # Get content types
        employee_ct = ContentType.objects.get_for_model(Employee)
        review_ct = ContentType.objects.get_for_model(WeeklyReview)
        user_ct = ContentType.objects.get_for_model(User)
        
        # Define permissions for HR
        permissions_to_add = [
            # Employee permissions
            Permission.objects.get(content_type=employee_ct, codename='view_employee'),
            Permission.objects.get(content_type=employee_ct, codename='change_employee'),
            
            # Weekly Review permissions
            Permission.objects.get(content_type=review_ct, codename='view_weeklyreview'),
            Permission.objects.get(content_type=review_ct, codename='add_weeklyreview'),
            Permission.objects.get(content_type=review_ct, codename='change_weeklyreview'),
            
            # User view permission
            Permission.objects.get(content_type=user_ct, codename='view_user'),
        ]
        
        # Add permissions to group
        for perm in permissions_to_add:
            hr_group.permissions.add(perm)
        
        self.stdout.write(self.style.SUCCESS(
            f'Added {len(permissions_to_add)} permissions to HR group'
        ))
        
        # Create HR user if doesn't exist
        hr_username = 'hr'
        hr_email = 'approtechcse@gmail.com'
        hr_password = 'hr123'
        
        try:
            hr_user = User.objects.get(username=hr_username)
            self.stdout.write(f'HR user "{hr_username}" already exists')
        except User.DoesNotExist:
            hr_user = User.objects.create_user(
                username=hr_username,
                email=hr_email,
                password=hr_password,
                role='HR',
                is_staff=True  # Allow Django admin access
            )
            self.stdout.write(self.style.SUCCESS(
                f'Created HR user: {hr_username} with password: {hr_password}'
            ))
        
        # Add user to HR group
        hr_user.groups.add(hr_group)
        hr_user.is_staff = True
        hr_user.save()
        
        self.stdout.write(self.style.SUCCESS(
            f'HR user "{hr_username}" added to HR group and granted staff access'
        ))
        
        self.stdout.write(self.style.SUCCESS('\n' + '='*60))
        self.stdout.write(self.style.SUCCESS('HR SETUP COMPLETE!'))
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(f'Username: {hr_username}')
        self.stdout.write(f'Password: {hr_password}')
        self.stdout.write(f'Email: {hr_email}')
        self.stdout.write(f'Django Admin: http://127.0.0.1:8000/admin')
        self.stdout.write(f'Frontend App: http://localhost:3002')
        self.stdout.write(self.style.SUCCESS('='*60))
