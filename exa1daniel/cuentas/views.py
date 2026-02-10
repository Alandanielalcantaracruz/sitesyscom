from django.shortcuts import render

# Create your views here.
def cuentas(request):
    tipos_cuentas = [
        'Cuenta de Ahorro',
        'Cuenta Corriente',
        'Cuenta Nómina',
        'Cuenta Empresarial'
    ]
    return render(request, 'cuentas.html', {'tipos': tipos_cuentas})