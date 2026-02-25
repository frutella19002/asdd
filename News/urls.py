"""
URL configuration for News_Papers project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from .views import (NewsList, PostCreateView, PostUpdateView, PostDeleteView, ArticleCreateView, ArticleUpdateView, ArticleDeleteView, PostDetail)

urlpatterns = [
    path('', NewsList.as_view(), name='news'),
    path('search/', NewsList.as_view(), name='search'),

    path('create/', PostCreateView.as_view(), name='news_create'),
    path('<int:pk>/edit/', PostUpdateView.as_view(), name='news_edit'),
    path('<int:pk>/delete/', PostDeleteView.as_view(), name='news_delete'),
    path('<int:pk>/', PostDetail.as_view(), name='post_detail'),
    path('articles/create/', ArticleCreateView.as_view(), name='articles_create'),
    path('articles/<int:pk>/edit/', ArticleUpdateView.as_view(), name='articles_edit'),
    path('articles/<int:pk>/delete/', ArticleDeleteView.as_view(), name='articles_delete'),
]


