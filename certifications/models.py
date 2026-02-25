from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta


class Certificate(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='certificates')

    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)

    issue_date = models.DateField()
    expiry_date = models.DateField()

    certificate_file = models.FileField(upload_to='certificates/')

    is_verified = models.BooleanField(default=False)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.title} - {self.user.username}"

    def clean(self):
        if self.expiry_date <= self.issue_date:
            raise ValidationError("Expiry date must be after issue date.")

    def is_expired(self):
        return self.expiry_date < timezone.now().date()

    def is_expiring_soon(self):
        return self.expiry_date <= timezone.now().date() + timedelta(days=7)