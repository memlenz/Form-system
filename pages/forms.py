from django import forms
from .models import Contrat


class ContratForm(forms.ModelForm):
    class Meta:
        model = Contrat
        fields = ["lastname", "firstName", "contact", "email"]
