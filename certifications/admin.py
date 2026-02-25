from django.contrib import admin
from .models import Certificate


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'user',
        'organization',
        'issue_date',
        'expiry_date',
        'is_verified',
    )

    list_filter = (
        'is_verified',
        'organization',
        'issue_date',
        'expiry_date',
    )

    search_fields = (
        'title',
        'organization',
        'user__username',
    )

    ordering = ('-uploaded_at',)

    list_editable = ('is_verified',)