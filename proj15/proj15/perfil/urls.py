from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^perfil/(?P<nome>[a-z]+)?/?$', views.perfil, name='perfil'),
]
