
from django.db import models
from django.conf import settings
from django.core.validators import FileExtensionValidator


class Evento(models.Model):
    nome = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    categoria = models.CharField(max_length=50)
    descricao = models.TextField()

    # Imagem por URL (mantém as imagens antigas)
    imagem = models.URLField(blank=True)

    # Foto enviada pelo computador
    foto = models.ImageField(
        upload_to='eventos/',
        blank=True,
        null=True
    )

    # Documento PDF opcional
    arquivo_pdf = models.FileField(
        upload_to='documentos/eventos/',
        blank=True,
        null=True,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['pdf']
            )
        ]
    )

    destaque = models.BooleanField(default=False)
    publicado = models.BooleanField(default=True)

    def __str__(self):
        return self.nome


class Sessao(models.Model):
    evento = models.ForeignKey(
        Evento,
        on_delete=models.CASCADE,
        related_name='sessoes'
    )
    data = models.DateField()
    horario = models.TimeField()
    local = models.CharField(max_length=150)
    capacidade = models.PositiveIntegerField(default=30)
    ativa = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.evento.nome} - {self.data} às {self.horario}'


class Reserva(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reservas'
    )
    sessao = models.ForeignKey(
        Sessao,
        on_delete=models.CASCADE,
        related_name='reservas'
    )
    criada_em = models.DateTimeField(auto_now_add=True)
    ativa = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['usuario', 'sessao'],
                name='reserva_unica_por_usuario_sessao'
            )
        ]

    def __str__(self):
        return f'{self.usuario} - {self.sessao}'
