from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Lista de pedidos")

def detalhe(request, id):
    return HttpResponse(f"Detalhe do pedido #{id}")

