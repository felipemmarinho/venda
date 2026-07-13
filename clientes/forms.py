from django import forms
from .models import Clientes

class ClientesForm(forms.ModelForm):
    class Meta:
        model = Clientes
        exclude = ['id_cliente']

def save(self, commit=True):
  cliente = super().save(commit=False)

