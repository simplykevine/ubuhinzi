from django.db import models
from exercise.models import Exercise

class ExerciseOption(models.Model):
    option_id = models.AutoField(primary_key=True)
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE, related_name="options")
    option_text = models.TextField()
    image_url = models.URLField(blank=True, null=True)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"Option for Exercise {self.exercise_id} - {'Correct' if self.is_correct else 'Incorrect'}"