
from django.db import models
from django.conf import settings


class Complaint(models.Model):

    CATEGORY_CHOICES = [
        ('Road', 'Road'),
        ('Water', 'Water'),
        ('Electricity', 'Electricity'),
        ('Sanitation', 'Sanitation'),
        ('Other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]

    # Connect complaint with registered user
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='complaints'
    )

    citizen_name = models.CharField(max_length=100)

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    location = models.CharField(max_length=200)

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    # Admin Remarks
    admin_remarks = models.TextField(
        blank=True,
        default=''
    )

    # Citizen Complaint Reopening Request
    reopen_requested = models.BooleanField(
        default=False
    )

    # Reason for reopening complaint
    reopen_reason = models.TextField(
        blank=True,
        default=''
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
