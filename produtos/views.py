from django.shortcuts import render
from fabricantes.models import Fabricantes
from produtos.forms import ProdutosForm
from produtos.models import Produtos


# Create your views here.
def cadastro_produto(request):
    form = ProdutosForm()
    lista_produto = Produtos.objects.all()
    lista_fabricantes = Fabricantes.objects.all()  # pega todos os fabricantes

    contexto = {
        "form": form,
        "produtos": lista_produto,
        "fabricantes": lista_fabricantes
    }
    return render(request, 'produtos.html', contexto)
