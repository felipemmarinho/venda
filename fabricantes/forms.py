
from django import forms
from fabricantes.models import Fabricantes


class FabricantesForm(forms.ModelForm):
    class Meta:
        model = Fabricantes
        exclude = ['id_fabricante']

def save(self, commit=True):
  fabricante = super().save(commit=False)