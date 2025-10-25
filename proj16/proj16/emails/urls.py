from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^email/(?P<email>[\w\.-]+@[\w\.-]+\.\w{2,4})/$', views.email, name='email'),
]
