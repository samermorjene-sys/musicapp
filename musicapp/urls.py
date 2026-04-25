from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('', views.home, name='home'),
    path('login/', views.connexion, name='login'),
    path('logout/', views.deconnexion, name='logout'),
    path('inscription/', views.inscription, name='inscription'),

    # Songs utilisateur
    path('songs/', views.songs_list, name='songs_list'),
    path('songs/<int:pk>/', views.song_detail, name='song_detail'),

    # Artistes utilisateur
    path('artistes/', views.artistes_list, name='artistes_list'),
    path('artistes/<int:pk>/', views.artiste_detail, name='artiste_detail'),

    # Admin Songs CRUD
    path('admin-panel/songs/', views.admin_songs_list, name='admin_songs_list'),
    path('admin-panel/songs/ajouter/', views.song_add, name='song_add'),
    path('admin-panel/songs/<int:pk>/modifier/', views.song_edit, name='song_edit'),
    path('admin-panel/songs/<int:pk>/supprimer/', views.song_delete, name='song_delete'),

    # Admin Artistes CRUD
    path('admin-panel/artistes/', views.admin_artistes_list, name='admin_artistes_list'),
    path('admin-panel/artistes/ajouter/', views.artiste_add, name='artiste_add'),
    path('admin-panel/artistes/<int:pk>/modifier/', views.artiste_edit, name='artiste_edit'),
    path('admin-panel/artistes/<int:pk>/supprimer/', views.artiste_delete, name='artiste_delete'),
]
