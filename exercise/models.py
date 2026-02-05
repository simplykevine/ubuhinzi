from django.db import models
from lesson.models import Lesson

class Exercise(models.Model):
    QUESTION_TYPE_CHOICES = (
        ('MCQ', 'Multiple Choice Question'),
        ('FIB', 'Fill in the Blank'),
    )

    exercise_id = models.AutoField(primary_key=True)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="exercises")
    question_type = models.CharField(max_length=10, choices=QUESTION_TYPE_CHOICES)
    instruction = models.TextField()

    def __str__(self):
        return f"Exercise for Lesson {self.lesson.title}"