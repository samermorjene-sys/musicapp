from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q
from .models import Song, Artiste
from .forms import InscriptionForm, ArtisteForm, SongForm


def is_admin(user):
    return user.is_authenticated and user.is_staff


# ─────────────────────────────────────────────
#  AUTH
# ─────────────────────────────────────────────

def inscription(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Bienvenue {user.first_name} ! Votre compte a été créé avec succès.')
            return redirect('home')
        else:
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = InscriptionForm()
    return render(request, 'registration/inscription.html', {'form': form})


def connexion(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'Bienvenue {user.first_name or user.username} !')
            return redirect('home')
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    return render(request, 'registration/login.html')


def deconnexion(request):
    logout(request)
    messages.info(request, 'Vous avez été déconnecté.')
    return redirect('login')


# ─────────────────────────────────────────────
#  HOME (nouveautés)
# ─────────────────────────────────────────────

@login_required
def home(request):
    genre = request.GET.get('genre', '')
    search = request.GET.get('q', '')
    songs = Song.objects.select_related('artiste').order_by('-date_ajout')

    if genre:
        songs = songs.filter(genre=genre)
    if search:
        songs = songs.filter(
            Q(titre__icontains=search) |
            Q(artiste__nom__icontains=search) |
            Q(genre__icontains=search)
        )

    recent_songs = Song.objects.select_related('artiste').order_by('-date_ajout')[:6]
    genres = Song._meta.get_field('genre').choices

    context = {
        'songs': songs,
        'recent_songs': recent_songs,
        'genres': genres,
        'selected_genre': genre,
        'search_query': search,
    }
    return render(request, 'music/home.html', context)


# ─────────────────────────────────────────────
#  SONGS - UTILISATEUR (lecture seule)
# ─────────────────────────────────────────────

@login_required
def songs_list(request):
    genre = request.GET.get('genre', '')
    search = request.GET.get('q', '')
    songs = Song.objects.select_related('artiste').order_by('-date_ajout')

    if genre:
        songs = songs.filter(genre=genre)
    if search:
        songs = songs.filter(
            Q(titre__icontains=search) |
            Q(artiste__nom__icontains=search)
        )

    genres = Song._meta.get_field('genre').choices
    return render(request, 'music/songs_list.html', {
        'songs': songs,
        'genres': genres,
        'selected_genre': genre,
        'search_query': search,
    })


@login_required
def song_detail(request, pk):
    song = get_object_or_404(Song, pk=pk)
    related_songs = Song.objects.filter(artiste=song.artiste).exclude(pk=pk)[:4]
    return render(request, 'music/song_detail.html', {'song': song, 'related_songs': related_songs})


# ─────────────────────────────────────────────
#  SONGS - ADMIN (CRUD)
# ─────────────────────────────────────────────

@user_passes_test(is_admin, login_url='/login/')
def admin_songs_list(request):
    search = request.GET.get('q', '')
    songs = Song.objects.select_related('artiste').order_by('-date_ajout')
    if search:
        songs = songs.filter(
            Q(titre__icontains=search) | Q(artiste__nom__icontains=search)
        )
    return render(request, 'music/admin_songs_list.html', {'songs': songs, 'search_query': search})


@user_passes_test(is_admin, login_url='/login/')
def song_add(request):
    if request.method == 'POST':
        form = SongForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Chanson ajoutée avec succès !')
            return redirect('admin_songs_list')
    else:
        form = SongForm()
    return render(request, 'music/song_form.html', {'form': form, 'title': 'Ajouter une chanson'})


@user_passes_test(is_admin, login_url='/login/')
def song_edit(request, pk):
    song = get_object_or_404(Song, pk=pk)
    if request.method == 'POST':
        form = SongForm(request.POST, request.FILES, instance=song)
        if form.is_valid():
            form.save()
            messages.success(request, 'Chanson modifiée avec succès !')
            return redirect('admin_songs_list')
    else:
        form = SongForm(instance=song)
    return render(request, 'music/song_form.html', {'form': form, 'title': 'Modifier la chanson', 'song': song})


@user_passes_test(is_admin, login_url='/login/')
def song_delete(request, pk):
    song = get_object_or_404(Song, pk=pk)
    if request.method == 'POST':
        song.delete()
        messages.success(request, 'Chanson supprimée avec succès !')
        return redirect('admin_songs_list')
    return render(request, 'music/song_confirm_delete.html', {'song': song})


# ─────────────────────────────────────────────
#  ARTISTES - UTILISATEUR (lecture seule)
# ─────────────────────────────────────────────

@login_required
def artistes_list(request):
    search = request.GET.get('q', '')
    artistes = Artiste.objects.all().order_by('nom')
    if search:
        artistes = artistes.filter(
            Q(nom__icontains=search) | Q(pays__icontains=search)
        )
    return render(request, 'music/artistes_list.html', {'artistes': artistes, 'search_query': search})


@login_required
def artiste_detail(request, pk):
    artiste = get_object_or_404(Artiste, pk=pk)
    songs = artiste.songs.order_by('-date_ajout')
    return render(request, 'music/artiste_detail.html', {'artiste': artiste, 'songs': songs})


# ─────────────────────────────────────────────
#  ARTISTES - ADMIN (CRUD)
# ─────────────────────────────────────────────

@user_passes_test(is_admin, login_url='/login/')
def admin_artistes_list(request):
    search = request.GET.get('q', '')
    artistes = Artiste.objects.all().order_by('nom')
    if search:
        artistes = artistes.filter(Q(nom__icontains=search) | Q(pays__icontains=search))
    return render(request, 'music/admin_artistes_list.html', {'artistes': artistes, 'search_query': search})


@user_passes_test(is_admin, login_url='/login/')
def artiste_add(request):
    if request.method == 'POST':
        form = ArtisteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Artiste ajouté avec succès !')
            return redirect('admin_artistes_list')
    else:
        form = ArtisteForm()
    return render(request, 'music/artiste_form.html', {'form': form, 'title': 'Ajouter un artiste'})


@user_passes_test(is_admin, login_url='/login/')
def artiste_edit(request, pk):
    artiste = get_object_or_404(Artiste, pk=pk)
    if request.method == 'POST':
        form = ArtisteForm(request.POST, request.FILES, instance=artiste)
        if form.is_valid():
            form.save()
            messages.success(request, 'Artiste modifié avec succès !')
            return redirect('admin_artistes_list')
    else:
        form = ArtisteForm(instance=artiste)
    return render(request, 'music/artiste_form.html', {'form': form, 'title': 'Modifier l\'artiste', 'artiste': artiste})


@user_passes_test(is_admin, login_url='/login/')
def artiste_delete(request, pk):
    artiste = get_object_or_404(Artiste, pk=pk)
    if request.method == 'POST':
        artiste.delete()
        messages.success(request, 'Artiste supprimé avec succès !')
        return redirect('admin_artistes_list')
    return render(request, 'music/artiste_confirm_delete.html', {'artiste': artiste})
