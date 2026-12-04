from django.urls import path

from contas import views as contas
from eventos import views as eventos
from geracao import views as geracao

urlpatterns = [
    path("", contas.inicio, name="inicio"),
    path("login/", contas.login, name="login"),
    path("eventos/", eventos.listar, name="eventos"),
    path("geracao/", geracao.tela, name="geracao"),
    path("dados/", geracao.dados, name="geracao_dados"),
]