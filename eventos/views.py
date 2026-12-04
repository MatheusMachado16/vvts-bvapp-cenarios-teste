from django.shortcuts import render

from config.dados import carregar
from contas.acesso import pode_ver_eventos, usuario_logado
from eventos.servicos import SEVERIDADES, filtrar, periodo_invalido


def listar(request):
    usuario = usuario_logado(request)
    if not pode_ver_eventos(usuario):
        return render(request, "sem_permissao.html", status=403)
    usinas = [u for u in carregar("usinas") if u["nome"] in usuario["usinas"]]
    eventos = [e for e in carregar("eventos") if e["usina"] in usuario["usinas"]]
    return render(request, "eventos.html", {
        "eventos": filtrar(eventos, request.GET),
        "filtros": request.GET,
        "erro_periodo": periodo_invalido(request.GET),
        "usinas": [u["nome"] for u in usinas],
        "inversores": [i for u in usinas for i in u["inversores"]],
        "severidades": SEVERIDADES,
    })
