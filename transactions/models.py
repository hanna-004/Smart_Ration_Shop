from django.db import models
from django.contrib.auth.models import User
from shops.models import RationShop
import uuid


class Bill(models.Model):
    bill_number = models.UUIDField(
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

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Bill {self.bill_number}"
