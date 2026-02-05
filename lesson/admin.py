from django.contrib import admin
from .models import Lesson

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('lesson_id', 'title', 'level', 'has_audio', 'has_images')
    list_filter = ('level', 'has_audio', 'has_images')
    search_fields = ('title', 'description')

