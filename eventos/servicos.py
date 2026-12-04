from datetime import datetime

SEVERIDADES = ["Informação", "Alerta", "Crítico"]
CAMPOS_EXATOS = ("severidade", "inversor", "usina")


def _data(texto):
    try:
        return datetime.strptime(texto, "%d/%m/%Y").date()
    except ValueError:
        return None


def periodo_invalido(filtros):
    inicio = _data(filtros.get("data_inicio", ""))
    fim = _data(filtros.get("data_fim", ""))
    return bool(inicio and fim and inicio > fim)


def _atende(evento, filtros):
    inicio = _data(filtros.get("data_inicio", ""))
    fim = _data(filtros.get("data_fim", ""))
    if periodo_invalido(filtros):
        inicio = fim = None
    dia = evento["quando"].date()
    if inicio and dia < inicio:
        return False
    if fim and dia > fim:
        return False
    return all(not filtros.get(c) or evento[c] == filtros[c] for c in CAMPOS_EXATOS)


def filtrar(eventos, filtros):
    datados = [{**e, "quando": datetime.fromisoformat(e["ocorrencia"])} for e in eventos]
    selecionados = [e for e in datados if _atende(e, filtros)]
    return sorted(selecionados, key=lambda e: e["quando"], reverse=True)
