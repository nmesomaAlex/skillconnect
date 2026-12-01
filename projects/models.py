from django.db import models
from django.conf import settings


class Project(models.Model):

    class Status(models.TextChoices):
        OPEN = 'OPEN','open'
        IN_PROGRESS = 'IN_PROGRESS','in progress'
        COMPLETED = 'COMPLETED','completed'
        CANCELLED = 'CANCELLED','cancelled'

    client = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='projects',
    )

    title = models.CharField( max_length=200)

    description = models.TextField()

    required_skills = models.TextField()

    budget = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    deadline = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.OPEN,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
