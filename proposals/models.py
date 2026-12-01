from django.db import models
from django.conf import settings
from projects.models import Project


class Proposal(models.Model):

    class Status(models.TextChoices):
        PENDING = 'PENDING','pending'
        ACCEPTED = 'ACCEPTED','accepted'
        REJECTED = 'REJECTED','rejected'

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='proposals',
    )

    freelancer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='proposals',
    )

    cover_letter = models.TextField()

    proposed_budget = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    estimated_duration = models.CharField(max_length=100)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.freelancer.username} - {self.project.title}'