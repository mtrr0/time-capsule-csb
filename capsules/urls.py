from django.urls import path
from . import views

urlpatterns = [
    path('', views.capsule_list, name='list'),
]