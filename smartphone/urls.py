from django.urls import path
from .views import *

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns=[
    path('register/',RegisterView.as_view()),
    path('login/',LoginAPI.as_view()),
    path('token/',RefreshTokenView.as_view(),),
    path('profile/',ProfileView.as_view()),
    path('logout/',LogoutView.as_view()),
]