from django.db import models

class Level(models.Model):
    level_id = models.AutoField(primary_key=True)
    level_name = models.CharField(max_length=100, unique=True)
    description = models.TextField()

    def __str__(self):
        return self.level_name