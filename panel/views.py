from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .services import (
    obtener_estado_servidor,
    leer_whitelist,
    agregar_a_whitelist,
    eliminar_de_whitelist,
)


def dashboard(request):
    estado = obtener_estado_servidor()
    whitelist = leer_whitelist()
    return render(request, 'panel/dashboard.html', {
        'estado': estado,
        'whitelist': whitelist,
    })


@login_required
def agregar_jugador(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '')
        ok, msg = agregar_a_whitelist(nombre)
        if ok:
            messages.success(request, msg)
        else:
            messages.error(request, msg)
    return redirect('dashboard')


@login_required
def eliminar_jugador(request, nombre):
    if request.method == 'POST':
        ok, msg = eliminar_de_whitelist(nombre)
        if ok:
            messages.success(request, msg)
        else:
            messages.error(request, msg)
    return redirect('dashboard')
