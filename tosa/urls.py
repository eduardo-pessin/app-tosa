from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from .views import PetListView, AtendimentoCreateView, RegistroView

urlpatterns = [
    path("registro/", RegistroView.as_view(), name="registro"),
    path("login/", obtain_auth_token, name="login"),
    path("pets/", PetListView.as_view(), name="pet-list"),
    path("atendimentos/", AtendimentoCreateView.as_view(), name="atendimento-create"),
]