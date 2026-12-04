from django.shortcuts import render

from config.dados import carregar
from eventos.servicos import SEVERIDADES, filtrar


def listar(request):
    usinas = carregar("usinas")
    return render(request, "eventos.html", {
        "eventos": filtrar(carregar("eventos"), request.GET),
        "filtros": request.GET,
        "usinas": [u["nome"] for u in usinas],
        "inversores": [i for u in usinas for i in u["inversores"]],
        "severidades": SEVERIDADES,
    })
