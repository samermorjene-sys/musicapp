from django.contrib import admin
from .models import Artiste, Song


@admin.register(Artiste)
class ArtisteAdmin(admin.ModelAdmin):
    list_display = ['nom', 'pays', 'date_naissance', 'date_ajout']
    search_fields = ['nom', 'pays']
    list_filter = ['pays']


@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ['titre', 'artiste', 'genre', 'annee_sortie', 'date_ajout']
    search_fields = ['titre', 'artiste__nom']
    list_filter = ['genre', 'annee_sortie']
