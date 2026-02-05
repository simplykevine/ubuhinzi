from django.db import models

class Language(models.Model):
    language_id = models.AutoField(primary_key=True)
    language_name = models.CharField(max_length=50, unique=True)
    language_code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.language_name