from urllib import request
from django.shortcuts import render
from clientes.models import Clientes

# Create your views here.
def index(request):
    return render(request,'index.html')
# def principal(request):
#     return render(request,'principal.html')
# def principal(request):
#     usuario_nome = request.session.get("usuario_nome", "Desconhecido")
#     return render(request, "principal.html", {"usuario_nome": usuario_nome})

# def conta_clientes(request):
#     total_clientes = Clientes.objects.count()
#     contexto = {
#         'total_clientes': total_clientes
#         }
#     return render(request, 'principal.html', contexto)

def principal(request):
    usuario_nome = request.session.get("usuario_nome", "Desconhecido")
    total_clientes = Clientes.objects.count()
    contexto = {
        "usuario_nome": usuario_nome,
        "total_clientes": total_clientes
    }
    return render(request, "principal.html", contexto)