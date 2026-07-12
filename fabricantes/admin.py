from django.contrib import admin
from .models import Fabricantes
# Register your models here.


@admin.register(Fabricantes)
class FabricantesAdmin(admin.ModelAdmin):
    list_display = ("id_fabricante", "nome", "cnpj", "email", "status")
    fields = (
        "nome", "cnpj", "email", "status", "telefone", "cep", "endereco", "numero", "bairro", "cidade", "estado"
    )
    search_fields = ("nome", "cnpj")
    list_filter = ("nome", "status")

       