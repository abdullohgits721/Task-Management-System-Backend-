from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    phone_number = models.CharField(max_length=15)
    birth_date = models.DateField(blank=True, null=True)
    avatar = models.ImageField(
        blank=True,
        null=True,
        upload_to="avatars/",
        default="avatars/user-profile.png"
    )
    
    def __str__(self):
        return self.username
    
class Task(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title