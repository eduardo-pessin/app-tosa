from rest_framework import generics, permissions
from .models import Pet
from .serializers import PetSerializer, AtendimentoSerializer, RegistroSerializer
from django.views.generic import TemplateView

class RegistroView(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]


class PetListView(generics.ListCreateAPIView):
    serializer_class = PetSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Pet.objects.filter(usuario=self.request.user).prefetch_related("atendimentos")

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


class AtendimentoCreateView(generics.CreateAPIView):
    serializer_class = AtendimentoSerializer
    permission_classes = [permissions.IsAuthenticated]

class IndexView(TemplateView):
    template_name = "tosa/index.html"


class ManifestView(TemplateView):
    template_name = "tosa/manifest.json"
    content_type = "application/manifest+json"


class ServiceWorkerView(TemplateView):
    template_name = "tosa/sw.js"
    content_type = "application/javascript"