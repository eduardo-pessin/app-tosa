from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from .views import (
    RegistroView, PetListView, PetDetailView,
    AtendimentoCreateView, AtendimentoDetailView,
)

urlpatterns = [
    path("registro/", RegistroView.as_view(), name="registro"),
    path("login/", obtain_auth_token, name="login"),
    path("pets/", PetListView.as_view(), name="pet-list"),
    path("pets/<int:pk>/", PetDetailView.as_view(), name="pet-detail"),
    path("atendimentos/", AtendimentoCreateView.as_view(), name="atendimento-create"),
    path("atendimentos/<int:pk>/", AtendimentoDetailView.as_view(), name="atendimento-detail"),
]