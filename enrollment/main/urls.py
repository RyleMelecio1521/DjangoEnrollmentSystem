from django.urls import path
from . import views
from .views import get_courses


app_name = 'main'

urlpatterns = [
    path('', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('get_courses/', views.get_courses, name='get_courses'),
]