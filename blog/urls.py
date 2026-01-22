from django.urls import path
from . import views

urlpatterns = [
    path('', views.article_list, name='article_list'),
    path('signup/', views.signup, name='signup'),
    path('article/create/', views.article_create, name='article_create'),
    path('article/<int:pk>/', views.article_detail, name='article_detail'),
    path('article/<int:pk>/edit/', views.article_edit, name='article_edit'),
    path('article/<int:pk>/delete/', views.article_delete, name='article_delete'),
    path('article/<int:pk>/like/', views.like_article, name='like_article'),
    path('article/<int:pk>/comment/', views.add_comment, name='add_comment'),
]
