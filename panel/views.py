from django.shortcuts import render
from .services import obtener_estado_servidor


def dashboard(request):
    estado = obtener_estado_servidor()
    return render(request, 'panel/dashboard.html', {'estado': estado})
