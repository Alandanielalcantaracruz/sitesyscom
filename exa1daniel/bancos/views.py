from django.shortcuts import render

# Create your views here.
def bancos(request):
    return render(request, 'bancos.html')