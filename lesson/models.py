from django.db import models
from level.models import Level

class Lesson(models.Model):
    lesson_id = models.AutoField(primary_key=True)
    level = models.ForeignKey(Level, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    has_audio = models.BooleanField(default=False)
    has_images = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title}"