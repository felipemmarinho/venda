from django.urls import path
from . import views



app_name = 'produtos'

urlpatterns = [
    path('produtos/', views.cadastro_produto, name='produto'),   

]