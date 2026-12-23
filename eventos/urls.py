from django.contrib import admin
from django.urls import path
from . import views

app_name="eventos"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.inicio, name="inicio"),
    path('eventos/', views.lista_eventos, name='eventos'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('sair/', views.sair, name='logout'),
    path('entrar/', views.entrar, name='login'),
    path('meus-eventos/', views.meus_eventos, name='meus_eventos'),
    path('reservar/<int:sessao_id>/', views.reservar_evento, name='reservar_evento'),
    path('cancelar-reserva/<int:reserva_id>/', views.cancelar_reserva, name='cancelar_reserva'),
    path('eventos/detalhes/<slug:slug>/', views.detalhes_evento, name='detalhes_evento'),
]
