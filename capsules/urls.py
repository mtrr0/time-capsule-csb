from django.urls import path
from . import views

urlpatterns = [
    path('', views.capsule_list, name='list'),
    path('create/', views.capsule_create, name='create'),
    path('capsule/<int:capsule_id>/', views.capsule_detail, name='detail'),
    path('register/', views.register, name='register'),
]