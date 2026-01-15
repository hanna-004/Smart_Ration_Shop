from django.contrib import admin
from .models import (
    RationCard,
    RationRule,
    MonthlyRationRecord,
    RationIssueItem,
    StockArrival
)

# ============================
# RATION CARD
# ============================
@admin.register(RationCard)
class RationCardAdmin(admin.ModelAdmin):
    list_display = ('card_number', 'card_type', 'family_members', 'owner', 'shop')
    list_filter = ('card_type', 'shop')
    search_fields = ('card_number', 'owner__username')


# ============================
# RATION RULES (Govt Policy)
# ============================
@admin.register(RationRule)
class RationRuleAdmin(admin.ModelAdmin):
    list_display = ('card_type', 'item', 'quantity', 'per_person')
    list_filter = ('card_type', 'item')


# ============================
# MONTHLY RATION RECORD
# ============================
@admin.register(MonthlyRationRecord)
class MonthlyRationRecordAdmin(admin.ModelAdmin):
    list_display = (
        'ration_card',
        'shop',
        'month',
        'year',
        'entitlement_kg',
        'collected_kg',
        'remaining_kg'
    )
    list_filter = ('month', 'year', 'shop')
    search_fields = ('ration_card__card_number',)


# ============================
# RATION ISSUE ITEMS (AUDIT LOG)
# ============================
@admin.register(RationIssueItem)
class RationIssueItemAdmin(admin.ModelAdmin):
    list_display = (
        'issued_at',
        'item',
        'quantity',
        'get_card_number',
        'get_card_type',
        'get_shop'
    )

    list_filter = (
        'item',
        'monthly_record__shop',
        'issued_at'
    )

    search_fields = (
        'monthly_record__ration_card__card_number',
    )

    readonly_fields = (
        'issued_at',
        'item',
        'quantity',
        'monthly_record',
        'bill'
    )

    def get_card_number(self, obj):
        return obj.monthly_record.ration_card.card_number
    get_card_number.short_description = "Card Number"

    def get_card_type(self, obj):
        return obj.monthly_record.ration_card.get_card_type_display()
    get_card_type.short_description = "Card Type"

    def get_shop(self, obj):
        return obj.monthly_record.shop.name
    get_shop.short_description = "Shop"


# ============================
# STOCK ARRIVAL (NEW)
# ============================
@admin.register(StockArrival)
class StockArrivalAdmin(admin.ModelAdmin):
    list_display = (
        'shop',
        'item',
        'quantity',
        'arrival_date',
        'created_at'
    )

    list_filter = (
        'shop',
        'item',
        'arrival_date'
    )

    search_fields = (
        'shop__name',
    )

    ordering = ('-arrival_date',)
