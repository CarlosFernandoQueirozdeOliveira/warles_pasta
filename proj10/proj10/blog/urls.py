from django.urls import path
from . import views

urlpatterns = [
    path('blog/', views.index, name='blog_index'),
    path('blog/post/<int:ano>/<slug:slug>/', views.post, name='post'),
    path('blog/autor/<str:nome>/', views.autor, name='autor'),
]
