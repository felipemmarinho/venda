from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib import messages
from usuarios.forms import UsuarioForm
from usuarios.models import Usuarios

# Create your views here.
def excluir_usuario(request, usuario_id):
    try:
        usuario = Usuarios.objects.get(pk=usuario_id)
        usuario.delete()
    except Usuarios.DoesNotExist:
        pass
    return redirect("usuarios:usuario")
     
def troca_senha_view(request):
    if request.method == "POST":
        nova_senha = request.POST.get("nova_senha")
        confirma_senha = request.POST.get("confirma_senha")

        # Verifica se as senhas conferem
        if nova_senha != confirma_senha:
            messages.error(request, "As senhas não conferem.")
            return redirect("usuarios:troca_senha")

        # Recupera o usuário logado pela sessão
        usuario_id = request.session.get("usuario_id")
        if usuario_id:
            user = Usuarios.objects.get(id_usuario=usuario_id)
            user.set_senha(nova_senha)  # criptografa a nova senha
            user.situacao_senha = Usuarios.Situacao_senha.SENHA_OK  # atualiza situação
            user.save()
            messages.success(request, "Senha alterada com sucesso!")
            return redirect("principal")


    return render(request, "troca_senha.html")


def cadastro_usuario(request):
    form = UsuarioForm()
    # Busca os dados aqui também para que o 'usuarios.html' receba a lista
    lista_usuarios = Usuarios.objects.all()     
    contexto = {
        "form": form,
        "usuarios": lista_usuarios
    }
    return render(request, "usuarios.html", contexto)
    
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            # nome=Campo da tabela usuario 
            # username = nome do input do index.html, referente ao usuário
            user = Usuarios.objects.get(user_name=username)
            if user.check_senha(password):
                request.session["usuario_id"] = user.id_usuario
                request.session["usuario_nome"] = user.nome
                if user.situacao_senha == Usuarios.Situacao_senha.TROCA_SENHA:
                    return redirect("usuarios:troca_senha")               
                else:
                    return redirect("principal")
            else:
                messages.error(request,'Senha invélida.')
        except Usuarios.DoesNotExist:
            messages.error(request,"Usuário ou senha não cadastrado")

        return redirect("index")
    return(render(request,"index.html"))

def gravar_usuario(request):

    if request.method == 'POST':

        form = UsuarioForm(request.POST)

        print("É válido?", form.is_valid())
        print("Erros:", form.errors)

        if form.is_valid():

            usuario = form.save(commit=False)

            usuario.set_senha("123456")
            usuario.situacao_senha = Usuarios.Situacao_senha.TROCA_SENHA

            usuario.save()

            print("SALVOU!")

            return redirect('usuarios:usuario')

        return render(request, "usuarios.html", {"form": form})

    return redirect('usuarios:usuario')

def resetar_senha_usuario(request, id_usuario):
    try:
        usuario = Usuarios.objects.get(pk=id_usuario)
        usuario.set_senha("123456")  # criptografa a senha padrão
        usuario.situacao_senha = Usuarios.Situacao_senha.TROCA_SENHA  # define situação como "2"
        usuario.save()
        messages.success(request, f"A senha do usuário {usuario.nome} foi redefinida para 123456.")
    except Usuarios.DoesNotExist:
        messages.error(request, "Usuário não encontrado.")
    return redirect("usuarios:usuario")

def alterar_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuarios, id_usuario=usuario_id)

    if request.method == 'POST':
        usuario.nome = request.POST.get('nome')
        usuario.cpf = request.POST.get('cpf')
        usuario.telefone = request.POST.get('telefone')
        usuario.data_nascimento = request.POST.get('data_nascimento')
        usuario.cep = request.POST.get('cep')
        usuario.logradouro = request.POST.get('logradouro')
        usuario.numero = request.POST.get('numero')
        usuario.complemento = request.POST.get('complemento')
        usuario.bairro = request.POST.get('bairro')
        usuario.municipio = request.POST.get('municipio')
        usuario.email = request.POST.get('email')
        usuario.user_name = request.POST.get('user_name')

        sexo = request.POST.get('sexo')
        if sexo:
            usuario.sexo = sexo

        uf = request.POST.get('uf')
        if uf:
            usuario.uf = uf

        status = request.POST.get('status')
        if status:
            usuario.status = status

        usuario.save()
        messages.success(request, f'Usuário "{usuario.nome}" alterado com sucesso!')
        return redirect('usuarios:usuario')

    return render(request, 'alteraUsuario.html', {'usuario': usuario})

