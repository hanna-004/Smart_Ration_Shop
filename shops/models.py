from django.db import models
from django.contrib.auth.models import User

class RationShop(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    owner = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Stock(models.Model):
    shop = models.OneToOneField(RationShop, on_delete=models.CASCADE)
    rice = models.IntegerField(default=0)
    wheat = models.IntegerField(default=0)
    sugar = models.IntegerField(default=0)
    kerosene = models.IntegerField(default=0)

    CROWD_CHOICES = (
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    )
    crowd_status = models.CharField(max_length=10, choices=CROWD_CHOICES, default='low')
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Stock - {self.shop.name}"
