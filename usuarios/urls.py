from django.urls import path
from . import views

app_name = "usuarios"

urlpatterns = [
    path("usuario/", views.cadastro_usuario, name="usuario"),
    path("gravar/", views.gravar_usuario, name="gravar_usuario"),
    path("login/", views.login_view, name="login"),
    path("troca_senha/", views.troca_senha_view, name="troca_senha"),
    path("excluir/<int:usuario_id>/", views.excluir_usuario, name="excluir_usuario"),
    path("resetar_senha/<int:usuario_id>/", views.resetar_senha_usuario, name="resetar_senha_usuario"),
    path("alterar/<int:usuario_id>/", views.alterar_usuario, name="alterar_usuario"),

]
