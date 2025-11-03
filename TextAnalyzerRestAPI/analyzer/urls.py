from django.urls import path
from . import views

urlpatterns = [
    path('stats/', views.TextStatsAPIView.as_view(), name='api-stats'),
]
