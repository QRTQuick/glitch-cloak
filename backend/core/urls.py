from django.urls import path
from . import views

urlpatterns = [
    path('user/', views.UserView.as_view(), name='user'),
    path('spaces/', views.SpaceListCreateView.as_view(), name='spaces'),
    path('spaces/<int:pk>/', views.SpaceDetailView.as_view(), name='space-detail'),
    path('oauth/vercel/', views.VercelOAuthView.as_view(), name='vercel-oauth'),
    path('oauth/google/', views.GoogleOAuthView.as_view(), name='google-oauth'),
    path('oauth/github/', views.GitHubOAuthView.as_view(), name='github-oauth'),
]