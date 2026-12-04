from django.core.paginator import Paginator
from django.shortcuts import render

from config.dados import carregar
from contas.acesso import pode_ver_eventos, usuario_logado
from eventos.servicos import SEVERIDADES, filtrar, periodo_invalido


EVENTOS_POR_PAGINA = 10


def listar(request):
    usuario = usuario_logado(request)
    if not pode_ver_eventos(usuario):
        return render(request, "sem_permissao.html", status=403)
    usinas = [u for u in carregar("usinas") if u["nome"] in usuario["usinas"]]
    eventos = [e for e in carregar("eventos") if e["usina"] in usuario["usinas"]]
    paginador = Paginator(filtrar(eventos, request.GET), EVENTOS_POR_PAGINA)
    pagina = paginador.get_page(request.GET.get("pagina"))
    consulta = request.GET.copy()
    consulta.pop("pagina", None)
    return render(request, "eventos.html", {
        "pagina": pagina,
        "consulta": consulta.urlencode(),
        "eventos": pagina.object_list,
        "filtros": request.GET,
        "erro_periodo": periodo_invalido(request.GET),
        "usinas": [u["nome"] for u in usinas],
        "inversores": [i for u in usinas for i in u["inversores"]],
        "severidades": SEVERIDADES,
    })
