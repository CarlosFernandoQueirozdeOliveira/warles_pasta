from django.urls import re_path, path
from . import views

urlpatterns = [
    path('blog/', views.index, name='blog_index'),
    re_path(r'^blog/post/(?P<ano>\d{4})/(?P<mes>\d{2})/(?P<slug>[-\w]+)/$', views.post, name='post'),
]
