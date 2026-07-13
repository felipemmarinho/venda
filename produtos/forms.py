from django import forms
from produtos.models import Produtos


class ProdutosForm(forms.ModelForm):
    class Meta:
        model = Produtos
        exclude = ['id_produto']
    def clean_preco_venda(self):
        valor = self.cleaned_data['preco_venda']
        return valor

    def clean_preco_compra(self):
        valor = self.cleaned_data['preco_compra']
        return valor

    def save(self, commit=True):
        produto = super().save(commit=False)

        if commit:
            produto.save()

        return produto
    