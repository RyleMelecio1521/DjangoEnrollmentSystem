from django.urls import path
from . import views


app_name = 'main'

urlpatterns = [
    path('', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('get_courses/', views.get_courses, name='get_courses'),
    path('step2/', views.step2, name='step2'),
    path('freshman/', views.freshman_academic_history, name='freshman'),
]