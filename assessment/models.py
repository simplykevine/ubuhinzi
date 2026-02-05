from django.db import models
from level.models import Level

class Assessment(models.Model):
    assessment_id = models.AutoField(primary_key=True)
    level = models.ForeignKey(Level, on_delete=models.CASCADE, related_name="assessments")
    total_marks = models.PositiveIntegerField()
    due_date = models.DateField()

    def __str__(self):
        return f"Assessment for {self.level.level_name}"