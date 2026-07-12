from django.contrib import messages
from django.shortcuts import redirect, render,get_object_or_404
from clientes.forms import ClientesForm
from clientes.models import Clientes

# Create your views here.
# exclusão do cliente
def excluir_cliente(request, cliente_id):
    try:
        cliente = Clientes.objects.get(pk=cliente_id)
        cliente.delete()
    except Clientes.DoesNotExist:
        pass
    return redirect("clientes:cliente")
def cliente(request):
    form = ClientesForm()
    lista_clientes = Clientes.objects.all()
    contexto = {
        "form": form,
        "clientes": lista_clientes
    }
    return render(request, 'clientes.html', contexto)

# gravar cliente

def gravar_cliente(request):

    if request.method == 'POST':

        form = ClientesForm(request.POST)

        print("É válido?", form.is_valid())
        print("Erros:", form.errors)

        if form.is_valid():

            cliente = form.save(commit=False)            

            cliente.save()

            print("SALVOU!")

            return redirect('clientes:cliente')

        return render(request, "clientes.html", {"form": form})

    return redirect('clientes:cliente')

# alterar

def alterar_cliente(request, cliente_id):
    cliente = get_object_or_404(Clientes, id_cliente=cliente_id)

    if request.method == 'POST':
        cliente.nome = request.POST.get('nome')
        cliente.cpf = request.POST.get('cpf')
        cliente.telefone = request.POST.get('telefone')
        cliente.data_nascimento = request.POST.get('data_nascimento')
        cliente.cep = request.POST.get('cep')
        cliente.logradouro = request.POST.get('logradouro')
        cliente.numero = request.POST.get('numero')
        cliente.complemento = request.POST.get('complemento')
        cliente.bairro = request.POST.get('bairro')
        cliente.municipio = request.POST.get('municipio')
        cliente.email = request.POST.get('email')
        cliente.user_name = request.POST.get('user_name')

        sexo = request.POST.get('sexo')
        if sexo:
            cliente.sexo = sexo

        uf = request.POST.get('uf')
        if uf:
            cliente.uf = uf

        status = request.POST.get('status')
        if status:
            cliente.status = status

        cliente.save()
        messages.success(request, f'Cliente "{cliente.nome}" alterado com sucesso!')
        return redirect('clientes:cliente')

    return render(request, 'Alteraclientes.html', {'cliente': cliente})