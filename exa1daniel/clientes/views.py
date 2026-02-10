from django.shortcuts import render

# Create your views here.
def clientes(request):
    lista_clientes = [
        'Juan Pérez',
        'Ana López',
        'Pedro García',
        'María Hernández',
        'Luis Martínez'
    ]
    return render(request, 'clientes.html', {'clientes': lista_clientes})