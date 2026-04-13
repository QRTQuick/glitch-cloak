from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Space, VercelLink, GoogleLink, GitHubLink

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'stripe_customer_id', 'paystack_customer_code']

class SpaceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Space
        fields = ['id', 'name', 'plan_type', 'created_at']
        read_only_fields = ['created_at']