from django.db import models


GENRE_CHOICES = [
    ('pop', 'Pop'),
    ('rock', 'Rock'),
    ('hip_hop', 'Hip-Hop'),
    ('rnb', 'R&B'),
    ('jazz', 'Jazz'),
    ('classical', 'Classique'),
    ('electronic', 'Électronique'),
    ('reggae', 'Reggae'),
    ('country', 'Country'),
    ('latin', 'Latin'),
    ('metal', 'Métal'),
    ('indie', 'Indie'),
    ('other', 'Autre'),
]


class Artiste(models.Model):
    nom = models.CharField(max_length=200, verbose_name="Nom de l'artiste")
    biographie = models.TextField(blank=True, verbose_name="Biographie")
    date_naissance = models.DateField(null=True, blank=True, verbose_name="Date de naissance")
    pays = models.CharField(max_length=100, blank=True, verbose_name="Pays d'origine")
    photo = models.ImageField(upload_to='artists/', blank=True, null=True, verbose_name="Photo")
    date_ajout = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Artiste"
        verbose_name_plural = "Artistes"
        ordering = ['nom']

    def __str__(self):
        return self.nom


class Song(models.Model):
    titre = models.CharField(max_length=200, verbose_name="Titre")
    artiste = models.ForeignKey(Artiste, on_delete=models.CASCADE, related_name='songs', verbose_name="Artiste")
    genre = models.CharField(max_length=50, choices=GENRE_CHOICES, default='pop', verbose_name="Genre")
    duree = models.PositiveIntegerField(help_text="Durée en secondes", default=0, verbose_name="Durée (sec)")
    annee_sortie = models.PositiveIntegerField(null=True, blank=True, verbose_name="Année de sortie")
    cover = models.ImageField(upload_to='songs/covers/', blank=True, null=True, verbose_name="Couverture")
    description = models.TextField(blank=True, verbose_name="Description")
    date_ajout = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Chanson"
        verbose_name_plural = "Chansons"
        ordering = ['-date_ajout']

    def __str__(self):
        return f"{self.titre} - {self.artiste.nom}"

    def duree_formatee(self):
        minutes = self.duree // 60
        secondes = self.duree % 60
        return f"{minutes}:{secondes:02d}"
