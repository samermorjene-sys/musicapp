from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Song, Artiste


class InscriptionForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Email")
    first_name = forms.CharField(max_length=50, required=True, label="Prénom")
    last_name = forms.CharField(max_length=50, required=True, label="Nom")

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
            field.widget.attrs['placeholder'] = field.label


class ArtisteForm(forms.ModelForm):
    class Meta:
        model = Artiste
        fields = ['nom', 'biographie', 'date_naissance', 'pays', 'photo']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Nom de l'artiste"}),
            'biographie': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Biographie de l\'artiste...'}),
            'date_naissance': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'pays': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Pays d'origine"}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
        }


class SongForm(forms.ModelForm):
    class Meta:
        model = Song
        fields = ['titre', 'artiste', 'genre', 'duree', 'annee_sortie', 'cover', 'description']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre de la chanson'}),
            'artiste': forms.Select(attrs={'class': 'form-select'}),
            'genre': forms.Select(attrs={'class': 'form-select'}),
            'duree': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Durée en secondes (ex: 210)'}),
            'annee_sortie': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 2024'}),
            'cover': forms.FileInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Description...'}),
        }
