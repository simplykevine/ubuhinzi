from django.contrib import admin
from .models import Assessment

@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ('assessment_id', 'level', 'total_marks')
    search_fields = ('level', 'total_marks',)
    list_filter = ('level',)