from django import forms
from .models import ProfilEmploye

class ProfilEmployeForm(forms.ModelForm):
    class Meta:
        model = ProfilEmploye
        fields = [
            'metier', 'prenom', 'nom', 'matricule', 'date_naissance',
            'adresse', 'telephone', 'email', 'induction_hse', 'photo'
        ]
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'border rounded px-3 py-2 w-full'
            })


from django import forms
from .models import FichePointage

class FichePointageForm(forms.ModelForm):
    class Meta:
        model = FichePointage
        fields = [
            'numero_fiche', 'entreprise_nom', 'entreprise_logo',
            'date_debut', 'date_fin', 'horaire_quart', 'quart_type',
            'secteur_travaux', 'designation_travaux'
        ]
        widgets = {
            'date_debut': forms.DateInput(attrs={'type': 'date'}),
            'date_fin': forms.DateInput(attrs={'type': 'date'}),
            'designation_travaux': forms.Textarea(attrs={'rows': 3}),
        }

from django import forms
from .models import FichePointage

class FichePointageForm(forms.ModelForm):
    class Meta:
        model = FichePointage
        fields = '__all__'
        exclude = ['numero_fiche', 'entreprise_nom']
        widgets = {
            'entreprise_logo': forms.ClearableFileInput(attrs={'class': 'w-24 h-24 mx-auto'}),
            'entreprise_nom': forms.TextInput(attrs={'class': 'w-full border rounded px-2 py-1'}),
            'numero_fiche': forms.TextInput(attrs={'class': 'w-full border rounded px-2 py-1'}),
            'date_debut': forms.DateInput(attrs={'class': 'w-full border rounded px-2 py-1', 'type': 'date'}),
            'date_fin': forms.DateInput(attrs={'class': 'w-full border rounded px-2 py-1', 'type': 'date'}),
            'horaire_quart': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'quart_type': forms.Select(attrs={'class': 'w-full border rounded px-2 py-1'}),
            'secteur_travaux': forms.TextInput(attrs={'class': 'w-full border rounded px-2 py-1'}),
            'designation_travaux': forms.Textarea(attrs={'class': 'w-full border rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400'}),
        }

from django import forms
from django.forms import modelformset_factory
from .models import FichePointage, LignePointage

class FichePointageForm(forms.ModelForm):
    class Meta:
        model = FichePointage
        fields = [
            "date_debut",
            "date_fin",
            "horaire_quart",
            "quart_type",
            "secteur_travaux",
            "designation_travaux",
        ]
        widgets = {
            "date_debut": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "date_fin": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "secteur_travaux": forms.TextInput(attrs={"class": "form-control"}),
            "designation_travaux": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }


class LignePointageForm(forms.ModelForm):
    class Meta:
        model = LignePointage
        exclude = ("fiche",)
        widgets = {
            "employe": forms.Select(attrs={"class": "form-control"}),
            "lundi": forms.NumberInput(attrs={"class": "form-control", "step": "0.5"}),
            "mardi": forms.NumberInput(attrs={"class": "form-control", "step": "0.5"}),
            "mercredi": forms.NumberInput(attrs={"class": "form-control", "step": "0.5"}),
            "jeudi": forms.NumberInput(attrs={"class": "form-control", "step": "0.5"}),
            "vendredi": forms.NumberInput(attrs={"class": "form-control", "step": "0.5"}),
            "samedi": forms.NumberInput(attrs={"class": "form-control", "step": "0.5"}),
            "dimanche": forms.NumberInput(attrs={"class": "form-control", "step": "0.5"}),
        }


LignePointageFormSet = modelformset_factory(
    LignePointage,
    form=LignePointageForm,
    extra=1,  # Une ligne vide par défaut
    can_delete=True
)
