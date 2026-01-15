from django.contrib import admin
from .models import Bill


@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = ('bill_number', 'citizen', 'shop', 'created_at')
    list_filter = ('shop', 'created_at')
    search_fields = ('bill_number', 'citizen__username')
