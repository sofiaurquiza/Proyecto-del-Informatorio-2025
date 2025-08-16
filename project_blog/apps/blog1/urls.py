
from django.contrib import admin
from django.urls import path, include
from . import views
from .views import PostListView, PostDetailView, PostDeleteView, ComentarioCreateView, PostCreateView, PostUpdateView
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('mostrarPosts/', views.mostrarPosts),
    path('mostrarUsuarios/', views.mostrarUsuarios),
    path('filtrarPostID/', views.filtrarPostID),
    path('eliminarPost/', views.eliminarPost),
    path('cargarPost/', views.agregarPost),
    path('postMenorID/', views.mostrarPostMenorID),
    path('', PostListView.as_view(), name='post-list'),
    path('detail/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    # path('detail/<int:pk>/delete/', PostDeleteView.as_view(), name='post-delete'),
    path ('post/<int:pk>/delete/', views.post_delete, name='post-delete'),
    path ('post/<int:pk>/comentar/', ComentarioCreateView.as_view(), name='comentar_post'),
    path ('crear/', PostCreateView.as_view(), name='post-create'),
    path ('post/<int:pk>/update/', views.PostUpdateView.as_view(), name='post-update'),
    
]