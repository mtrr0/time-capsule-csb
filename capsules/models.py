from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Capsule(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    unlock_at = models.DateTimeField()

    def is_unlocked(self):
        return timezone.now() >= self.unlock_at

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']