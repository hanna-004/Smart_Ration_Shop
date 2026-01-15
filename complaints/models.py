from django.db import models
from django.contrib.auth.models import User
from shops.models import RationShop
import uuid

class Complaint(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('under_review', 'Under Review'),
        ('action_taken', 'Action Taken'),
        ('rejected', 'Rejected'),
    )

    complaint_id = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    citizen = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    shop = models.ForeignKey(
        RationShop,
        on_delete=models.CASCADE
    )

    description = models.TextField()

    # Optional image evidence uploaded by citizen
    evidence = models.ImageField(
        upload_to='complaints/',
        blank=True,
        null=True
    )

    # Government action status
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    # ✅ NEW: Government action / remarks
    action_note = models.TextField(
        blank=True,
        null=True,
        help_text="Official government action or remarks"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.complaint_id} - {self.shop.name}"
