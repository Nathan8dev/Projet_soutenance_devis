from django import forms
from .models import Particulier, Entreprise

class ParticulierForm(forms.ModelForm):
    class Meta:
        model = Particulier
        fields = ['nom', 'prenom', 'lieu', 'email', 'contact1', 'infos_supp']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control py-3', 'placeholder': 'Nom du client'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control py-3', 'placeholder': 'Prenom du client'}),
            'lieu': forms.TextInput(attrs={'class': 'form-control py-3', 'placeholder': 'lieu de résidance'}),
            'email': forms.EmailInput(attrs={'class': 'form-control py-3', 'placeholder': 'E-mail du client'}),
            'contact1': forms.NumberInput(attrs={'class': 'form-control py-3', 'placeholder': 'Contact 1'}),
            'infos_supp': forms.Textarea(attrs={'class': 'form-control', 'cols': 30, 'rows': 7, 'placeholder': 'Informations supplémentaire'}),
        }

class EntrepriseForm(forms.ModelForm):
    class Meta:
        model = Entreprise
        fields = ['nom', 'date_creation', 'immatriculation', 'lieu', 'email', 'contact1', 'infos_supp']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control py-3', 'placeholder': 'Nom de l\'entreprise'}),
            'date_creation': forms.DateInput(attrs={'class': 'form-control py-3', 'type': 'date'}),
            'immatriculation': forms.TextInput(attrs={'class': 'form-control py-3', 'placeholder': 'Immatriculation'}),
            'lieu': forms.TextInput(attrs={'class': 'form-control py-3', 'placeholder': 'lieu de résidance'}),
            'email': forms.EmailInput(attrs={'class': 'form-control py-3', 'placeholder': 'E-mail de l\'entreprise'}),
            'contact1': forms.NumberInput(attrs={'class': 'form-control py-3', 'placeholder': 'Contact 1'}),
            'infos_supp': forms.Textarea(attrs={'class': 'form-control', 'cols': 30, 'rows': 7, 'placeholder': 'Informations supplémentaire'}),
        }
