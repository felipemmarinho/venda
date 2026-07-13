from django.shortcuts import redirect, render,get_object_or_404
from fabricantes.forms import FabricantesForm
from fabricantes.models import Fabricantes
from django.contrib import messages

# Create your views here.
def fabricante(request):
    form = FabricantesForm()
    lista_fabricantes = Fabricantes.objects.all()
    contexto = {
        "form": form,
        "fabricantes": lista_fabricantes
    }
    return render(request, 'fabricantes.html', contexto)


# exclusão do fabricante
def excluir_fabricante(request, fabricante_id):
    try:
        fabricante = Fabricantes.objects.get(pk=fabricante_id)
        fabricante.delete()
    except Fabricantes.DoesNotExist:
        pass
    return redirect("fabricantes:fabricante")

# gravar cliente

def gravar_fabricante(request):

    if request.method == 'POST':

        form = FabricantesForm(request.POST)

        print("É válido?", form.is_valid())
        print("Erros:", form.errors)

        if form.is_valid():

            fabricante = form.save(commit=False)            

            fabricante.save()

            print("SALVOU!")

            return redirect('fabricantes:fabricante')

        return render(request, "fabricantes.html", {"form": form})

    return redirect('fabricantes:fabricante')

# alterar

def alterar_fabricante(request, fabricante_id):
    fabricante = get_object_or_404(Fabricantes, pk=fabricante_id)

    if request.method == 'POST':
        fabricante.nome = request.POST.get('nome')
        fabricante.cnpj = request.POST.get('cnpj')
        fabricante.telefone = request.POST.get('telefone')        
        fabricante.cep = request.POST.get('cep')
        fabricante.logradouro = request.POST.get('endereco')
        fabricante.numero = request.POST.get('numero')
        fabricante.complemento = request.POST.get('complemento')
        fabricante.bairro = request.POST.get('bairro')
        fabricante.municipio = request.POST.get('municipio')
        fabricante.email = request.POST.get('email')

        uf = request.POST.get('estado')
        if uf:
            fabricante.uf = uf

        status = request.POST.get('status')
        if status:
            fabricante.status = status

        fabricante.save()
        messages.success(request, f'Fabricante "{fabricante.nome}" alterado com sucesso!')
        return redirect('fabricantes:fabricante')
    
    return render(request, 'AlterarFabricante.html', {'fabricante': fabricante})
