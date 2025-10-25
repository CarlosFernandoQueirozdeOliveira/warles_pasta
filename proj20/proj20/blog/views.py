from django.shortcuts import render

from django.http import HttpResponse, HttpResponseBadRequest, Http404

POSTS = [
    {"ano": 2025, "mes": 10, "slug": "django-urlconf-avancado", "titulo": "URLConf Avançado"},
    {"ano": 2024, "mes": 12, "slug": "regex-e-re_path", "titulo": "Regex e re_path"},
]

def index(request):
    return HttpResponse("Lista de posts: " + ", ".join(p["titulo"] for p in POSTS))

def post(request, ano, mes, slug):
    try:
        ano = int(ano)
        mes = int(mes)
    except ValueError:
        return HttpResponseBadRequest("Ano e mês devem ser numéricos.")

    if not (2000 <= ano <= 2030):
        return HttpResponseBadRequest("Ano deve estar entre 2000 e 2030.")
    if not (1 <= mes <= 12):
        return HttpResponseBadRequest("Mês deve estar entre 01 e 12.")

    for p in POSTS:
        if p["ano"] == ano and p["mes"] == mes and p["slug"] == slug:
            return HttpResponse(f"{p['titulo']} ({ano}-{mes:02d})")
    raise Http404("Post não encontrado.")

