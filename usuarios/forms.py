from django import forms
from .models import Usuarios

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuarios
        exclude = ['id_usuario', 'senha', 'situacao_senha']

def save(self, commit=True):
  usuario = super().save(commit=False)

#   criptografa a senha
  usuario.set_senha(self.cleaned_data["senha"])

  if commit:
    usuario.save()

  return usuario