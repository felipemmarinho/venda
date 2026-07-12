from django.urls import path
from .views import index,principal
from core import views
from django.shortcuts import render

urlpatterns = [
    path('', index, name='index'),
    path('principal/',views.principal,name='principal'),        
]
