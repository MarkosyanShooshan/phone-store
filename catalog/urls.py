from django.urls import path
from . import views
from .views import phone_list

urlpatterns=[
    path("", views.phone_list, name='phone_list'),
]