from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    )

    LITERACY_LEVEL_CHOICES = (
        ('level_1', 'Beginner'),
        ('level_2', 'Intermediate'),
        ('level_3', 'Pro'),
    )

    user_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    preferred_language = models.ForeignKey(
        'language.Language',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='preferred_users'
    )
    literacy_level = models.CharField(
        max_length=20,
        choices=LITERACY_LEVEL_CHOICES,
        default='level_1'
    )
    phone_number = models.CharField(max_length=15, unique=True, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name if self.name else self.username

    # Custom methods
    def select_language(self):
        """Allow user to select their preferred language"""
        pass

    def download_progress(self):
        """Download user progress data"""
        pass

    def download_offline_content(self):
        """Download offline content for the user"""
        pass