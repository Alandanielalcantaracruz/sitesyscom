from django.urls import path
from . import views

urlpatterns = [
    path("hola-alumnos", views.index)
]