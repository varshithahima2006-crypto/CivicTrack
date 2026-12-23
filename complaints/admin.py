
from django.contrib import admin
from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'citizen_name',
        'title',
        'category',
        'location',
        'status',
        'reopen_requested',
        'owner',
        'created_at',
    )

    list_filter = (
        'status',
        'reopen_requested',
        'category',
        'created_at',
    )

    search_fields = (
        'citizen_name',
        'title',
        'location',
        'admin_remarks',
        'reopen_reason',
    )

    list_editable = (
        'status',
    )

    ordering = ('-created_at',)

    list_per_page = 10

    # Admin form fields
    fields = (
        'citizen_name',
        'title',
        'category',
        'location',
        'description',
        'status',
        'admin_remarks',
        'reopen_requested',
        'reopen_reason',
        'owner',
        'created_at',
    )

    readonly_fields = (
        'created_at',
    )
