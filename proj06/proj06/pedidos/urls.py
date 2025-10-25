from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='pedidos_index'),
    path('<int:id>/', views.detalhe, name='pedido_detalhe'),
]

