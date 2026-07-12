from django import forms
from produtos.models import Produtos


class ProdutosForm(forms.ModelForm):
    class Meta:
        model = Produtos
        exclude = ['id_produto']

    def save(self, commit=True):
        produto = super().save(commit=False)

        if commit:
            produto.save()

        return produto