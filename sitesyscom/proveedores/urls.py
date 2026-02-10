from django.urls import path
from . import views

urlpatterns = [
    path("hola-proveedores", views.index)
]