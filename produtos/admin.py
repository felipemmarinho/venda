from django.contrib import admin
from produtos.models import Produtos
from .models import Produtos


# Register your models here.



@admin.register(Produtos)
class ProdutosAdmin(admin.ModelAdmin):
    list_display = ('nome_produto', 'preco_venda', 'preco_compra')
