from django.urls import path
from . import views

app_name = 'clientes'

urlpatterns = [
    path('cliente/', views.cliente, name='cliente'),    
    path('gravar_cliente/', views.gravar_cliente, name='gravar_cliente'),
    path('excluir_cliente/<int:cliente_id>/', views.excluir_cliente, name='excluir_cliente'),
    path('alterar_cliente/<int:cliente_id>/', views.alterar_cliente, name='alterar_cliente'),
    

]