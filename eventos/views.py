
from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import Evento, Sessao, Reserva
from django.db import transaction
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.cache import never_cache


def inicio(request):
    return render(request, 'eventos/inicio.html')


def lista_eventos(request):
    eventos = Evento.objects.filter(
        publicado=True
    ).prefetch_related('sessoes')

    return render(request, 'eventos/eventos.html', {
        'eventos': eventos
    })


def detalhes_evento(request, slug):

    evento = get_object_or_404(
        Evento,
        slug=slug,
        publicado=True
    )

    sessoes = evento.sessoes.all()

    for sessao in sessoes:
        reservas_ativas = sessao.reservas.filter(
            ativa=True
        ).count()

        sessao.vagas_disponiveis = (
            sessao.capacidade - reservas_ativas
        )

        if sessao.ativa and sessao.vagas_disponiveis > 0:
            sessao.status = 'Aberta'
        else:
            sessao.status = 'Encerrada'

    evento.status = (
        'Inscrições abertas'
        if any(s.status == 'Aberta' for s in sessoes)
        else 'Inscrições encerradas'
    )

    primeira_sessao = sessoes.first()

    if primeira_sessao:
        evento.local = primeira_sessao.local
        evento.data = primeira_sessao.data.strftime('%d/%m/%Y')
    else:
        evento.local = 'Local a definir'
        evento.data = 'Data a definir'

    todos_eventos = Evento.objects.filter(
        publicado=True
    ).prefetch_related('sessoes')

    return render(request, 'eventos/detalhes_evento.html', {
        'evento': evento,
        'sessoes': sessoes,
        'todos_eventos': todos_eventos,
    })


@never_cache
def cadastro(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'As senhas não são iguais.')
            return redirect('cadastro')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Esse usuário já existe.')
            return redirect('cadastro')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Esse e-mail já está cadastrado.')
            return redirect('cadastro')

        usuario = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, usuario)

        messages.success(request, 'Cadastro realizado com sucesso!')
        return redirect('inicio')

    return render(request, 'eventos/cadastro.html')


def sair(request):
    logout(request)
    return redirect('inicio')


def entrar(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario is not None:
            login(request, usuario)
            messages.success(request, 'Login realizado com sucesso!')
            return redirect('inicio')

        messages.error(request, 'Usuário ou senha incorretos.')

    return render(request, 'eventos/login.html')


@login_required
def meus_eventos(request):

    reservas = Reserva.objects.filter(
        usuario=request.user,
        ativa=True
    ).select_related('sessao', 'sessao__evento')

    return render(request, 'eventos/meus_eventos.html', {
        'reservas': reservas
    })


@login_required
def reservar_evento(request, sessao_id):

    if request.method != 'POST':
        return redirect('eventos')

    with transaction.atomic():

        sessao = get_object_or_404(
            Sessao.objects.select_for_update(),
            id=sessao_id,
            ativa=True
        )

        reserva_existente = Reserva.objects.filter(
            usuario=request.user,
            sessao=sessao,
            ativa=True
        ).exists()

        if reserva_existente:
            messages.warning(
                request,
                'Você já reservou essa sessão.',
                extra_tags='reserva'
            )

        else:
            quantidade = Reserva.objects.filter(
                sessao=sessao,
                ativa=True
            ).count()

            if quantidade >= sessao.capacidade:
                messages.error(
                    request,
                    'Não há mais vagas disponíveis.',
                    extra_tags='reserva'
                )

            else:
                reserva, criada = Reserva.objects.get_or_create(
                    usuario=request.user,
                    sessao=sessao,
                    defaults={'ativa': True}
                )

                if not criada:
                    reserva.ativa = True
                    reserva.save(update_fields=['ativa'])

                messages.success(
                    request,
                    'Reserva realizada com sucesso!',
                    extra_tags='reserva'
                )

    return redirect('detalhes_evento', slug=sessao.evento.slug)

@login_required
def cancelar_reserva(request, reserva_id):

    if request.method != 'POST':
        return redirect('meus_eventos')

    reserva = get_object_or_404(
        Reserva,
        id=reserva_id,
        usuario=request.user,
        ativa=True
    )

    reserva.ativa = False
    reserva.save(update_fields=['ativa'])

    messages.success(
        request,
        'Reserva cancelada com sucesso!',
        extra_tags='reserva'
    )

    return redirect('meus_eventos')


@staff_member_required
def painel_eventos(request):

    eventos = Evento.objects.all().prefetch_related('sessoes')

    total_eventos = eventos.count()
    total_reservas = Reserva.objects.filter(ativa=True).count()

    reservas = Reserva.objects.filter(
        ativa=True
    ).select_related(
        'usuario',
        'sessao',
        'sessao__evento'
    ).order_by('usuario__username')

    return render(request, 'eventos/painel_eventos.html', {
        'eventos': eventos,
        'total_eventos': total_eventos,
        'total_reservas': total_reservas,
        'reservas': reservas,
    })
