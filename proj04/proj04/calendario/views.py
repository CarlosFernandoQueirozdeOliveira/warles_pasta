from django.shortcuts import render
from django.http import HttpResponse, HttpResponseBadRequest

def data(request, ano, mes):
    if 1 <= mes <= 12:
        return HttpResponse(f"Ano: {ano}, Mês: {mes:02d}")
    return HttpResponseBadRequest("Mês inválido. Use 1 a 12.")

