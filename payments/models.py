from django.db import models
from proposals.models import Proposal


class Payment(models.Model):

    class Status(models.TextChoices):
        PENDING = 'PENDING','pending'
        PROCESSING = 'PROCESSING','processing'
        COMPLETED = 'COMPLETED','completed'
        FAILED = 'FAILED','failed'
        REFUNDED = 'REFUNDED','refunded'

    proposal = models.OneToOneField(
        Proposal,
        on_delete=models.PROTECT,
        related_name='payment',
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )

    transaction_reference = models.CharField(
        max_length=100,
        unique=True,
        blank=True,
        null=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    paid_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f'Payment for {self.proposal.project.title}'
