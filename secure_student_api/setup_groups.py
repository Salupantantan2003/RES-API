"""
Part B: Run this after migrations to create groups and sample users.
Usage:  python manage.py shell < setup_groups.py
"""
from django.contrib.auth.models import User, Group

# Create Groups (Part B)
for role in ['Admin', 'Faculty', 'Student']:
    Group.objects.get_or_create(name=role)
    print(f"[OK] Group '{role}' created.")

# Create sample users
users = [
    {'username': 'admin_user',   'password': 'Admin@1234',   'role': 'Admin'},
    {'username': 'faculty_user', 'password': 'Faculty@1234', 'role': 'Faculty'},
    {'username': 'student_user', 'password': 'Student@1234', 'role': 'Student'},
]

for u in users:
    user, created = User.objects.get_or_create(username=u['username'])
    if created:
        user.set_password(u['password'])
        user.save()
    group = Group.objects.get(name=u['role'])
    user.groups.add(group)
    print(f"[OK] User '{u['username']}' assigned to '{u['role']}'.")

print("\nSetup complete! Use these credentials in Postman:")
for u in users:
    print(f"  {u['role']:<10} username={u['username']:<15} password={u['password']}")
