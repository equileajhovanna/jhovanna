from django.shortcuts import render

def nosotros(request):
    return render(request, 'nosotros.html')

def sesion(request):
    return render(request, 'sesion.html')

def registrarse(request):
    return render(request, 'Registrarse.html')
