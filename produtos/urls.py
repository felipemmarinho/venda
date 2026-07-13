from django.urls import path
from . import views



app_name = 'produtos'

urlpatterns = [
    path('produtos/', views.cadastro_produto, name='produto'),
    path('gravar_produto/', views.gravar_produto, name='gravar_produto'),
    path('excluir_produto/<int:produto_id>/', views.excluir_produto, name='excluir_produto'),
    path('alterar_produto/<int:produto_id>/', views.alterar_produto, name='alterar_produto'), 

]