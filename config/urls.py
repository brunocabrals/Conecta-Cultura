"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from eventos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio, name='inicio'),
    path('eventos/', views.lista_eventos, name='eventos'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('sair/', views.sair, name='logout'),
    path('entrar/', views.entrar, name='login'),
    path('meus-eventos/', views.meus_eventos, name='meus_eventos'),
    path('painel-eventos/', views.painel_eventos, name='painel_eventos'),
    path('reservar/<int:sessao_id>/', views.reservar_evento, name='reservar_evento'),
    path('cancelar-reserva/<int:reserva_id>/', views.cancelar_reserva, name='cancelar_reserva'),
    path('eventos/detalhes/<slug:slug>/', views.detalhes_evento, name='detalhes_evento'),
]