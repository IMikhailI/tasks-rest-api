from django.db import models


class Task(models.Model):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("done", "Done"),
    ]

    title = models.CharField(max_length=255)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id} | {self.title} | {self.status}"

