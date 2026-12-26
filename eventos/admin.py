from django.contrib import admin
from .models import Evento, Sessao, Reserva


class SessaoInline(admin.TabularInline):
    model = Sessao
    extra = 1


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'categoria', 'destaque', 'publicado')
    prepopulated_fields = {'slug': ('nome',)}
    inlines = [SessaoInline]
    fields = (
        'nome',
        'slug',
        'categoria',
        'descricao',
        'imagem',
        'foto',
        'destaque',
        'publicado',
    )


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'sessao', 'criada_em', 'ativa')
    list_filter = ('ativa',)