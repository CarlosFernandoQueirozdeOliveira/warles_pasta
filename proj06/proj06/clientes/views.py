from django.shortcuts import render

from django.http import HttpResponse

def index(request):
    return HttpResponse("Lista de clientes")

def detalhe(request, id):
    return HttpResponse(f"Detalhe do cliente #{id}")

