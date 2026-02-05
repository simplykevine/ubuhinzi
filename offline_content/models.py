from django.db import models
from users.models import User

class OfflineContent(models.Model):
    offline_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="offline_contents")
    download_date = models.DateTimeField(auto_now_add=True)
    sync_status = models.BooleanField(default=False)

    def __str__(self):
        return f"Offline content for {self.user.name}"