from rest_framework_simplejwt.views import TokenBlacklistView , TokenObtainPairView , TokenRefreshView
from django.urls import path
from .views import *

urlpatterns = [
    path('regis/' , RegisterApi.as_view()),
    # path('login/' , TokenObtainPairView.as_view()),
    path('login/' , LoginApi.as_view()),
    # path('refresh/' , TokenRefreshView.as_view()),
    path('refresh/' , TokenApi.as_view()),
    # path('logout/' , TokenBlacklistView.as_view()),
    path('logout/' , LogoutApi.as_view()),
    path('test/' , test),
]