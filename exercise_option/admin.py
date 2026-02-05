from django.contrib import admin
from .models import ExerciseOption

# Register your models here.
@admin.register(ExerciseOption)
class ExerciseOptionAdmin(admin.ModelAdmin):
    list_display = ('option_id', 'exercise', 'option_text', 'is_correct')
    list_filter = ('exercise', 'is_correct')
    search_fields = ('option_text', 'exercise__lesson__title')