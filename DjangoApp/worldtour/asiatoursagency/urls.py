from django.urls import path
from . import views

# define the list of url patters 
urlpatterns=[
    path('',views.index),
]