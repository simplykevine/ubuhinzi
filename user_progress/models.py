from django.db import models
from users.models import User
from lesson.models import Lesson

class UserProgress(models.Model):
    progress_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    completion_status = models.BooleanField(default=False)
    score = models.PositiveIntegerField()
    last_accessed = models.DateTimeField()

    def __str__(self):
        return f"{self.user.name}'s Progress in {self.lesson.title}"