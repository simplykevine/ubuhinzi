from django.contrib import admin
from .models import Exercise

@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ('exercise_id', 'lesson', 'question_type', 'instruction')
    list_filter = ('lesson', 'question_type')
    search_fields = ('instruction', 'lesson__title')

