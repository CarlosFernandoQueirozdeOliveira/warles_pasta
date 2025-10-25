from django.shortcuts import render
from django.http import HttpResponse, Http404

# "Banco" em memória só para demonstração
POSTS = [
    {"ano": 2025, "slug": "django-basico", "titulo": "Django Básico", "autor": "Ana"},
    {"ano": 2024, "slug": "urls-e-views", "titulo": "URLs e Views", "autor": "Carlos"},
    {"ano": 2025, "slug": "path-e-slug", "titulo": "path() e slug", "autor": "Ana"},
]

def index(request):
    titulos = ", ".join(p["titulo"] for p in POSTS)
    return HttpResponse(f"Posts: {titulos}")

def post(request, ano, slug):
    for p in POSTS:
        if p["ano"] == ano and p["slug"] == slug:
            return HttpResponse(f"{p['titulo']} ({p['ano']}) - Autor: {p['autor']}")
    raise Http404("Post não encontrado.")

def autor(request, nome):
    filtrados = [p for p in POSTS if p["autor"].lower() == nome.lower()]
    if not filtrados:
        return HttpResponse(f"Sem posts do autor: {nome}")
    titulos = ", ".join(p["titulo"] for p in filtrados)
    return HttpResponse(f"Posts de {nome}: {titulos}")

