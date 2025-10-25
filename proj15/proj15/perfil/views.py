from django.shortcuts import render

from django.http import HttpResponse

def perfil(request, nome=None):
    if nome:
        return HttpResponse(f"Usuário: {nome}")
    return HttpResponse("Visitante")

