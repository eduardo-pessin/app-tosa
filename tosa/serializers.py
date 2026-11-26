from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import Pet, Atendimento


class RegistroSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])

    class Meta:
        model = get_user_model()
        fields = ["username", "password"]

    def create(self, dados):
        return get_user_model().objects.create_user(**dados)


class AtendimentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Atendimento
        fields = [
            "id", "pet", "data", "cobranca", "servico",
            "tipo_tosa", "adaptador", "lamina", "observacoes",
        ]

    def validate_pet(self, pet):
        if pet.usuario != self.context["request"].user:
            raise serializers.ValidationError("Esse pet não é seu.")
        return pet

    def validate(self, dados):
        servico = dados.get("servico")
        if servico == Atendimento.Servico.BANHO_E_TOSA and not dados.get("tipo_tosa"):
            raise serializers.ValidationError(
                {"tipo_tosa": "Escolha máquina ou tesoura para banho e tosa."}
            )
        if servico == Atendimento.Servico.SO_BANHO:
            dados["tipo_tosa"] = ""
            dados["adaptador"] = ""
            dados["lamina"] = ""
        return dados


class PetSerializer(serializers.ModelSerializer):
    atendimentos = AtendimentoSerializer(many=True, read_only=True)
    total_atendimentos = serializers.IntegerField(read_only=True)

    class Meta:
        model = Pet
        fields = ["id", "nome", "raca", "total_atendimentos", "atendimentos"]