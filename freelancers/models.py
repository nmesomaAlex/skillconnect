from django.db import models
from django.conf import settings


class FreelancerProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='freelancer_profile'
    )

    bio = models.TextField()
    skills = models.TextField()
    hourly_rate = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    location = models.CharField(max_length=100)

    portfolio_url = models.URLField(blank=True, null=True)

    profile_picture = models.ImageField(
        upload_to='freelancers_profiles/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username