from django.db import models
from django.contrib.auth.models import AbstractUser
from cryptography.fernet import Fernet
import os

# Generate or load encryption key
ENCRYPTION_KEY = os.getenv('ENCRYPTION_KEY', Fernet.generate_key())
cipher = Fernet(ENCRYPTION_KEY)

class EncryptedField(models.TextField):
    """Custom field to encrypt OAuth tokens"""
    def from_db_value(self, value, expression, connection):
        if value is None:
            return value
        return cipher.decrypt(value.encode()).decode()

    def to_python(self, value):
        if value is None:
            return value
        return value

    def get_prep_value(self, value):
        if value is None:
            return value
        return cipher.encrypt(value.encode()).decode()

class User(AbstractUser):
    stripe_customer_id = models.CharField(max_length=255, blank=True, null=True)
    paystack_customer_code = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        db_table = 'users'

class Space(models.Model):
    PLAN_CHOICES = [
        ('small_business', 'Small Business'),
        ('enterprise', 'Enterprise'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='spaces')
    name = models.CharField(max_length=255)
    plan_type = models.CharField(max_length=20, choices=PLAN_CHOICES, default='small_business')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'spaces'

    def __str__(self):
        return f"{self.user.username} - {self.name}"

class VercelLink(models.Model):
    space = models.OneToOneField(Space, on_delete=models.CASCADE, related_name='vercel_link')
    project_id = models.CharField(max_length=255)
    encrypted_token = EncryptedField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'vercel_links'

class GoogleLink(models.Model):
    space = models.OneToOneField(Space, on_delete=models.CASCADE, related_name='google_link')
    property_url = models.URLField()
    encrypted_token = EncryptedField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'google_links'

class GitHubLink(models.Model):
    space = models.OneToOneField(Space, on_delete=models.CASCADE, related_name='github_link')
    repo_full_name = models.CharField(max_length=255)  # e.g., 'owner/repo'
    encrypted_token = EncryptedField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'github_links'
