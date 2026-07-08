from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request,'index.html')
def principal(request):
    return render(request,'principal.html')
def principal(request):
    usuario_nome = request.session.get("usuario_nome", "Desconhecido")
    return render(request, "principal.html", {"usuario_nome": usuario_nome})

