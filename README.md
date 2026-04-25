# 🎵 MusicApp - Plateforme Musicale Django

Projet Django inspiré de Spotify avec gestion des chansons et artistes.

## 📋 Prérequis

- Python 3.10+
- pip

---

## 🚀 Installation & Lancement

### 1. Créer et activer l'environnement virtuel

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / Mac
python3 -m venv venv
source venv/bin/activate
```

### 2. Installer les dépendances

```bash
pip install django pillow
```

### 3. Appliquer les migrations (crée la base SQLite3)

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Créer un compte administrateur

```bash
python manage.py createsuperuser
```
> Renseignez un nom d'utilisateur, email et mot de passe.
> Ce compte aura accès au panneau d'administration complet.

### 5. Lancer le serveur

```bash
python manage.py runserver
```

### 6. Ouvrir dans le navigateur

- **Application** : http://127.0.0.1:8000
- **Django Admin** : http://127.0.0.1:8000/admin

---

## 👥 Rôles Utilisateurs

| Rôle | Accès |
|------|-------|
| **Admin** (`is_staff=True`) | Sidebar Admin : CRUD Chansons + CRUD Artistes |
| **Utilisateur** | Consulter Chansons + Artistes, Nouveautés |

> Pour rendre un utilisateur admin : aller dans http://127.0.0.1:8000/admin → Users → cocher "Staff status"

---

## 🗂️ Structure du Projet (MVT)

```
spotify_django/
│
├── manage.py
├── db.sqlite3                   # Base de données (générée automatiquement)
│
├── spotify_django/              # Configuration du projet
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── musicapp/                    # Application principale
│   ├── models.py                # Modèles : Artiste + Song (ForeignKey)
│   ├── views.py                 # Vues (logique métier)
│   ├── urls.py                  # URLs de l'application
│   ├── forms.py                 # Formulaires Django
│   └── admin.py                 # Interface Django Admin
│
├── templates/                   # Templates HTML (Django Template Language)
│   ├── base.html                # Template de base avec sidebar
│   ├── registration/
│   │   ├── login.html
│   │   └── inscription.html
│   └── music/
│       ├── home.html            # Accueil / Nouveautés
│       ├── songs_list.html      # Liste chansons (utilisateur)
│       ├── song_detail.html     # Détail chanson
│       ├── admin_songs_list.html
│       ├── song_form.html       # Ajouter/Modifier chanson
│       ├── song_confirm_delete.html
│       ├── artistes_list.html   # Liste artistes (utilisateur)
│       ├── artiste_detail.html  # Détail artiste + ses chansons
│       ├── admin_artistes_list.html
│       ├── artiste_form.html    # Ajouter/Modifier artiste
│       └── artiste_confirm_delete.html
│
├── static/                      # Fichiers statiques
└── media/                       # Uploads (photos artistes, covers)
```

---

## 🎯 Fonctionnalités

### Obligatoires ✅
- ✅ 2 modèles : `Artiste` + `Song` avec relation `ForeignKey`
- ✅ CRUD complet Chansons (Admin)
- ✅ CRUD complet Artistes (Admin)
- ✅ SQLite3 comme base de données
- ✅ Architecture MVT
- ✅ Templates Django + Bootstrap
- ✅ Environnement virtuel (venv)

### Supplémentaires ✅
- ✅ Système d'authentification (login / inscription / logout) → **+2 pts**
- ✅ Page d'accueil esthétique (style Spotify sombre) → **+2 pts**
- ✅ Framework CSS Bootstrap 5 → **+2 pts**
- ✅ Relation entre tables (Artiste → Songs) → **+4 pts**
- ✅ Recherche dans la base de données → **+1 pt**
- ✅ Upload d'images (cover chanson + photo artiste) → **+1 pt**

---

## 📦 Modèles de données

### Artiste
| Champ | Type |
|-------|------|
| nom | CharField |
| biographie | TextField |
| date_naissance | DateField |
| pays | CharField |
| photo | ImageField |
| date_ajout | DateTimeField |

### Song
| Champ | Type |
|-------|------|
| titre | CharField |
| artiste | ForeignKey(Artiste) |
| genre | CharField (choices) |
| duree | PositiveIntegerField |
| annee_sortie | PositiveIntegerField |
| cover | ImageField |
| description | TextField |
| date_ajout | DateTimeField |

---

## 🛠️ Technologies utilisées

- **Framework** : Django 4.x / 5.x
- **Base de données** : SQLite3
- **Langages** : Python, HTML, CSS
- **Framework CSS** : Bootstrap 5.3
- **Icônes** : Bootstrap Icons
- **Upload images** : Pillow
