from django.contrib import admin
from .models import LessonContent

# Register your models here.
@admin.register(LessonContent)
class LessonContentAdmin(admin.ModelAdmin):
    list_display = ('content_id', 'lesson', 'language', 'text_content', 'audio_url', 'image_url')
    list_filter = ('lesson', 'language')
    search_fields = ('lesson__title', 'text_content')