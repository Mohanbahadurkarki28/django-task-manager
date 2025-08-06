from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # One-to-many relationship
    title = models.CharField(max_length=200)                  # Task title
    description = models.TextField(blank=True)                # Optional description
    completed = models.BooleanField(default=False)            # Status
    created_at = models.DateTimeField(auto_now_add=True)      # Auto timestamp
    due_date = models.DateField(null=True, blank=True)        # Optional due date

    def __str__(self):
        return self.title
