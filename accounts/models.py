from django.contrib.auth.models import AbstractUser
from django.db import models

# Define ROLE_CHOICES before using it in the User model
ROLE_CHOICES = (
    ('admin', 'Admin'),
    ('responder', 'Security Team'),
    ('responder', 'DRRM TEAM'),
)

STATUS_CHOICES = (
    ('active', 'Active'),
    ('inactive', 'Inactive'),
)

class User(AbstractUser):
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='student'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active'
    )
    phone = models.CharField(max_length=15, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"