from urllib import request

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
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

def excluir_produto(request, produto_id):
    try:
        produto = Produtos.objects.get(pk=produto_id)
        produto.delete()
    except Produtos.DoesNotExist:
        pass
    return redirect("produtos:produto")

def gravar_produto(request):

    if request.method == 'POST':
        form = ProdutosForm(request.POST, request.FILES)
        # form = ProdutosForm(request.POST)

        print("É válido?", form.is_valid())
        print("Erros:", form.errors)

        if form.is_valid():

            produto = form.save(commit=False)            

            produto.save()

            print("SALVOU!")

            return redirect('produtos:produto')

        return render(request, "produtos.html", {"form": form})

    return redirect('produtos:produtos')


# alterar

def alterar_produto(request, produto_id):
    produto = get_object_or_404(Produtos, pk=produto_id)

    if request.method == 'POST':
        produto.nome_produto = request.POST.get('nome_produto')
        produto.preco_venda = request.POST.get('preco_venda')
        produto.preco_compra = request.POST.get('preco_compra')
        produto.cor_produto = request.POST.get('cor_produto')
        produto.dt_fabricacao = request.POST.get('dt_fabricacao')
        produto.descrcao_produto = request.POST.get('descrcao_produto')
       
        produto.fabricante = get_object_or_404(Fabricantes,id_fabricante=request.POST.get('fabricante'))
        produto.descricao_produto = request.POST.get('descricao_produto')
       
        if 'imagem_produto' in request.FILES:
            produto.imagem_produto = request.FILES['imagem_produto']
        
        produto.save()
        messages.success(request, f'Produto "{produto.nome_produto}" alterado com sucesso!')
        return redirect('produtos:produto')

    # return render(request, 'alterarproduto.html', {'produtos': produto})
    contexto = {
    "produto": produto,
    "fabricantes": Fabricantes.objects.all(),
    }   

    return render(request, 'alterarproduto.html', contexto)
