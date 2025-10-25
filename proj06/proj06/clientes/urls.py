from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='clientes_index'),
    path('<int:id>/', views.detalhe, name='cliente_detalhe'),
]
