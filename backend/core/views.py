from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model
from .models import Space, VercelLink, GoogleLink, GitHubLink
from .serializers import SpaceSerializer, UserSerializer

User = get_user_model()

class UserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

class SpaceListCreateView(generics.ListCreateAPIView):
    serializer_class = SpaceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Space.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class SpaceDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SpaceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Space.objects.filter(user=self.request.user)

class VercelOAuthView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Placeholder for Vercel OAuth flow
        # In production, redirect to Vercel OAuth URL
        return Response({"message": "Vercel OAuth not implemented yet"})

class GoogleOAuthView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Placeholder for Google OAuth flow
        return Response({"message": "Google OAuth not implemented yet"})

class GitHubOAuthView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Placeholder for GitHub OAuth flow
        return Response({"message": "GitHub OAuth not implemented yet"})