from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class Pet(models.Model):
    # Cada pet pertence a um usuário (quem fez o cadastro/login)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="pets",
    )
    nome = models.CharField(max_length=100)
    raca = models.CharField("raça", max_length=100, blank=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome

    @property
    def total_atendimentos(self):
        # É o número que aparece ao lado do nome: "Edmundo (2)"
        return self.atendimentos.count()


class Atendimento(models.Model):
    class Cobranca(models.TextChoices):
        PLANO = "plano", "Plano"
        AVULSO = "avulso", "Avulso"

    class Servico(models.TextChoices):
        SO_BANHO = "so_banho", "banho"
        BANHO_E_TOSA = "banho_e_tosa", "Banho e tosa"

    class TipoTosa(models.TextChoices):
        MAQUINA = "maquina", "Máquina"
        TESOURA = "tesoura", "Tesoura"

    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name="atendimentos",
    )
    data = models.DateField(default=timezone.localdate)
    cobranca = models.CharField(max_length=10, choices=Cobranca.choices)
    servico = models.CharField(max_length=15, choices=Servico.choices)

    # Campos da tosa: ficam vazios quando for só banho
    tipo_tosa = models.CharField(
        max_length=10, choices=TipoTosa.choices, blank=True
    )
    adaptador = models.CharField(max_length=50, blank=True)
    lamina = models.CharField("lâmina", max_length=50, blank=True)
    observacoes = models.TextField("observações", blank=True)

    class Meta:
        ordering = ["-data", "-id"]  # mais recente primeiro

    def __str__(self):
        return f"{self.pet.nome} - {self.data:%d/%m/%Y}"

    def clean(self):
        if self.servico == self.Servico.BANHO_E_TOSA and not self.tipo_tosa:
            raise ValidationError(
                {"tipo_tosa": "Escolha máquina ou tesoura para banho e tosa."}
            )
        if self.servico == self.Servico.SO_BANHO:
            # Só banho não tem dados de tosa
            self.tipo_tosa = ""
            self.adaptador = ""
            self.lamina = ""