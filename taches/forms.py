from django import forms

from .models import Tache


class TacheForm(forms.ModelForm):
    class Meta:
        model = Tache
        fields = ["titre", "description", "statut", "priorite"]
        labels = {
            "titre": "Titre de la tâche",
            "description": "Description",
            "statut": "Statut",
            "priorite": "Priorité",
        }
        help_texts = {
            "priorite": "Entier entre 1 et 3.",
        }

    def clean_titre(self):
        titre = self.cleaned_data.get("titre", "")
        if not titre or not titre.strip():
            raise forms.ValidationError("Le titre ne peut pas être vide.")
        return titre.strip()

    def clean_priorite(self):
        priorite = self.cleaned_data["priorite"]
        if not 1 <= priorite <= 3:
            raise forms.ValidationError("La priorité doit être entre 1 et 3.")
        return priorite
