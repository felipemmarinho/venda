from django.contrib import admin
from .models import Usuarios
# Register your models here.



# @admin.register(Usuarios)
# class UsuariosAdmin(admin.ModelAdmin):
#     # Exibe todos os campos automaticamente
#     list_display = [field.name for field in Usuarios._meta.get_fields()]

@admin.register(Usuarios)
class UsuariosAdmin(admin.ModelAdmin):
    # Mostra colunas na listagem
    list_display = ("id_usuario", "nome", "cpf", "email", "status")

    # NÃO inclua id_usuario nos fields
    # Se você quiser todos os campos editáveis:
    fields = (
        "nome", "user_name", "sexo", "situacao_senha", "cpf", "telefone",
        "data_nascimento", "cep", "logradouro", "numero", "complemento",
        "bairro", "municipio", "uf", "email", "status", "senha"
    )

    search_fields = ("nome", "cpf", "email", "user_name")
    list_filter = ("status", "sexo", "uf")



