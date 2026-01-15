from django.db import models
from django.contrib.auth.models import User
from shops.models import RationShop


# =========================
# CONSTANTS
# =========================
ITEM_CHOICES = (
    ('rice', 'Rice'),
    ('kerosene', 'Kerosene'),
)


# =========================
# RATION CARD
# =========================
class RationCard(models.Model):

    CARD_TYPE_CHOICES = (
        ('AAY', 'Yellow - AAY'),
        ('PHH', 'Pink - PHH'),
        ('NPHS', 'Blue - NPHS'),
        ('NPHN', 'White - NPHN'),
    )

    card_number = models.CharField(
        max_length=20,
        unique=True
    )

    card_type = models.CharField(
        max_length=10,
        choices=CARD_TYPE_CHOICES
    )

    family_members = models.PositiveIntegerField()

    owner = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    # 🔑 IMPORTANT: Each ration card belongs to ONE shop
    shop = models.ForeignKey(
        RationShop,
        on_delete=models.CASCADE,
        related_name='ration_cards'
    )

    def __str__(self):
        return f"{self.card_number} ({self.card_type})"


# =========================
# RATION RULES (ENTITLEMENT)
# =========================
class RationRule(models.Model):

    ITEM_CHOICES = (
        ('rice', 'Rice'),
        ('kerosene', 'Kerosene'),
    )

    card_type = models.CharField(max_length=10)
    item = models.CharField(max_length=20, choices=ITEM_CHOICES)

    quantity = models.FloatField(
        help_text="Entitlement quantity"
    )

    per_person = models.BooleanField(
        default=False,
        help_text="Is this per person?"
    )

    class Meta:
        unique_together = ('card_type', 'item')

    def __str__(self):
        scope = "per person" if self.per_person else "per family"
        return f"{self.card_type} - {self.item}: {self.quantity} ({scope})"


# =========================
# MONTHLY RATION RECORD
# =========================
class MonthlyRationRecord(models.Model):

    ration_card = models.ForeignKey(
        RationCard,
        on_delete=models.CASCADE
    )

    shop = models.ForeignKey(
        RationShop,
        on_delete=models.CASCADE
    )

    month = models.PositiveIntegerField()
    year = models.PositiveIntegerField()

    entitlement_kg = models.FloatField()
    collected_kg = models.FloatField()
    remaining_kg = models.FloatField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = ('ration_card', 'month', 'year')

    def __str__(self):
        return f"{self.ration_card.card_number} - {self.month}/{self.year}"


# =========================
# RATION ISSUE (TRANSACTIONS)
# =========================
class RationIssueItem(models.Model):

    monthly_record = models.ForeignKey(
        MonthlyRationRecord,
        on_delete=models.CASCADE,
        related_name='items'
    )

    # 🔹 Bill linkage (already correct)
    bill = models.ForeignKey(
        'transactions.Bill',
        on_delete=models.CASCADE,
        related_name='items',
        null=True,
        blank=True
    )

    item = models.CharField(max_length=20, choices=ITEM_CHOICES)
    quantity = models.FloatField()
    issued_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item} - {self.quantity}"


# =========================
# STOCK ARRIVAL (NEW MODULE)
# =========================
class StockArrival(models.Model):

    shop = models.ForeignKey(
        RationShop,
        on_delete=models.CASCADE,
        related_name='stock_arrivals'
    )

    item = models.CharField(
        max_length=20,
        choices=ITEM_CHOICES
    )

    quantity = models.FloatField(
        help_text="Quantity arrived (kg / liters)"
    )

    arrival_date = models.DateField()

    month = models.PositiveIntegerField()
    year = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('shop', 'item', 'month', 'year')

    def __str__(self):
        return f"{self.shop.name} - {self.item} ({self.month}/{self.year})"
