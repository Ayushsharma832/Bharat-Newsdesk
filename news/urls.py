from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.news_list, name='news_list'),
    path('<int:pk>/', views.news_detail, name='news_detail'),
    path('upload/', views.upload_news, name='upload_news'),
    path('api/districts/', views.get_districts, name='get_districts'),
]
