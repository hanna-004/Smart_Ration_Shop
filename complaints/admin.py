from django.contrib import admin
from .models import Complaint

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('complaint_id', 'shop', 'citizen', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('complaint_id', 'shop__name', 'citizen__username')

    fields = (
        'complaint_id',
        'citizen',
        'shop',
        'description',
        'evidence',
        'status',
        'action_note',
        'created_at',
    )

    readonly_fields = (
        'complaint_id',
        'citizen',
        'shop',
        'created_at',
    )
