from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('courses/', views.select_courses, name='courses-select'),
    path('login/', views.user_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.user_logout, name='logout'),
]