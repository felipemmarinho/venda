from django.urls import path
from . import views

app_name = 'fabricantes'

urlpatterns = [
    path('fabricante/', views.fabricante, name='fabricante'),    
    path('gravar_fabricante/', views.gravar_fabricante, name='gravar_fabricante'),
    path('excluir_fabricante/<int:fabricante_id>/', views.excluir_fabricante, name='excluir_fabricante'),
    path('alterar_fabricante/<int:fabricante_id>/', views.alterar_fabricante, name='alterar_fabricante'),
]