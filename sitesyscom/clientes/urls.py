from django.urls import path
from . import views

urlpatterns = [
    path("hola-clientes", views.index)
]