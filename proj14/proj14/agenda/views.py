from django.shortcuts import render

from django.http import HttpResponse, HttpResponseBadRequest
from datetime import datetime

def agenda(request, data):
    try:
        dt = datetime.strptime(data, "%Y-%m-%d")
    except ValueError:
        return HttpResponseBadRequest("Data inválida. Use YYYY-MM-DD.")
    return HttpResponse(f"Data válida: {dt.strftime('%Y-%m-%d')}")

