from django.contrib import admin
from .models import OfflineContent

@admin.register(OfflineContent)
class OfflineContentAdmin(admin.ModelAdmin):
    list_display = ('offline_id', 'user', 'download_date', 'sync_status')
    list_filter = ('sync_status', 'download_date')
    search_fields = ('user__username', 'user__name')