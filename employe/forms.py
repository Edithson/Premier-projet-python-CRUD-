# employe/forms.py

from django import forms
from .models import Employe

class EmployeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields = ['nom', 'email', 'poste', 'salaire']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'input w-full',
                'placeholder': 'Entrez le nom'
            }),
            'email': forms.TextInput(attrs={
                'class': 'input w-full',
                'placeholder': 'Entrez l\'adresse mail'
            }),
            'poste': forms.TextInput(attrs={
                'class': 'input w-full',
                'placeholder': 'Entrez le poste'
            }),
            'salaire': forms.TextInput(attrs={
                'class': 'input w-full',
                'type': 'number',
                'placeholder': 'Entrez le salaire'
            })
        }