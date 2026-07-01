from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, default='Pending')
    priority = models.CharField(max_length=20, default='Medium')
    due_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title