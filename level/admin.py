from django.contrib import admin
from .models import Level

@admin.register(Level)
class LevelAdmin(admin.ModelAdmin):
    list_display = ('level_id', 'level_name', 'description')
    search_fields = ('level_name',)