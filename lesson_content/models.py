from django.db import models
from lesson.models import Lesson
from language.models import Language

class LessonContent(models.Model):
    content_id = models.AutoField(primary_key=True)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="contents")
    language = models.ForeignKey(Language, on_delete=models.CASCADE, related_name="contents")
    text_content = models.TextField()
    audio_url = models.URLField(blank=True, null=True)
    image_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"Content for {self.lesson.title} in {self.language.language_name}"

    # Lesson Content Methods
    def is_text_only(self):
        return not self.audio_url and not self.image_url

    def play_audio(self):
        pass

    def display_image(self):
        pass