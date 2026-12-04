import math
from datetime import date
from decimal import Decimal

from django.conf import settings

ALTURA_GRAFICO = 300
PASSO_ESCALA = 500


def ano_corrente():
    return settings.ANO_CORRENTE or date.today().year


def formatar_kwh(valor):
    inteiro, decimais = f"{valor:,.2f}".split(".")
    return f"{inteiro.replace(',', '.')},{decimais}"


def anos_disponiveis(registros, atual):
    primeiro = min((int(r["mes"][:4]) for r in registros), default=atual)
    return list(range(primeiro, atual + 1))


def serie_mensal(registros, usina, ano):
    kwh = {int(r["mes"][5:7]): Decimal(str(r["kwh"]))
           for r in registros
           if r["usina"] == usina and r["mes"].startswith(f"{ano}-")}
    return [kwh.get(mes) for mes in range(1, 13)]


def escala_maxima(serie):
    maior = max((v for v in serie if v is not None), default=Decimal(0))
    return max(math.ceil(maior / PASSO_ESCALA), 1) * PASSO_ESCALA


def _altura(valor, maximo):
    if valor is None:
        return 0
    return round(valor / maximo * ALTURA_GRAFICO)


def _texto_tooltip(valor, mes, ano):
    if valor is None:
        return f"Sem dados - {mes:02d}/{ano}"
    return f"{formatar_kwh(valor)} kWh - {mes:02d}/{ano}"


def montar_grafico(serie, ano):
    maximo = escala_maxima(serie)
    return [
        {"numero": f"{mes:02d}",
         "estilo": f"height: {_altura(valor, maximo)}px",
         "tooltip": _texto_tooltip(valor, mes, ano)}
        for mes, valor in enumerate(serie, start=1)
    ]


def registros_das_usinas(registros, usinas):
    return [r for r in registros if r["usina"] in usinas]
