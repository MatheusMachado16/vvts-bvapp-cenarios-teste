from django.shortcuts import render
from django.http import JsonResponse

from config.dados import carregar
from contas.acesso import pode_ver_grafico, usuario_logado
from geracao.servicos import (ano_corrente, anos_disponiveis, montar_grafico,
                              registros_das_usinas, serie_mensal)


def tela(request):
    usuario = usuario_logado(request)
    if not pode_ver_grafico(usuario):
        return render(request, "sem_permissao.html", status=403)
    usina = usuario["usinas"][0]
    registros = registros_das_usinas(carregar("geracao"), usuario["usinas"])
    atual = ano_corrente()
    return render(request, "geracao.html", {
        "usina": usina,
        "ano": atual,
        "anos": anos_disponiveis(registros, atual),
        "meses": montar_grafico(serie_mensal(registros, usina, atual), atual),
    })


def _contexto_meses(request, ano):
    usuario = usuario_logado(request)
    usina = usuario["usinas"][0]
    registros = registros_das_usinas(carregar("geracao"), usuario["usinas"])
    return usuario, usina, registros


def dados(request):
    usuario = usuario_logado(request)
    if not pode_ver_grafico(usuario):
        return JsonResponse({"erro": "sem permissão"}, status=403)
    usina = usuario["usinas"][0]
    registros = registros_das_usinas(carregar("geracao"), usuario["usinas"])
    try:
        ano = int(request.GET.get("ano", ""))
    except ValueError:
        return JsonResponse({"erro": "ano inválido"}, status=400)
    if ano not in anos_disponiveis(registros, ano_corrente()):
        return JsonResponse({"erro": "ano indisponível"}, status=400)
    return JsonResponse({
        "ano": ano,
        "meses": montar_grafico(serie_mensal(registros, usina, ano), ano),
    })
