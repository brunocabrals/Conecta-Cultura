
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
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

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
