from datetime import datetime

SEVERIDADES = ["Informação", "Alerta", "Crítico"]
CAMPOS_EXATOS = ("severidade", "inversor", "usina")


def _data(texto):
    try:
        return datetime.strptime(texto, "%d/%m/%Y").date()
    except ValueError:
        return None


def _periodo(filtros):
    return _data(filtros.get("data_inicio", "")), _data(filtros.get("data_fim", ""))


def periodo_invalido(filtros):
    inicio, fim = _periodo(filtros)
    return bool(inicio and fim and inicio > fim)


def _atende(evento, filtros, inicio, fim):
    dia = evento["quando"].date()
    if inicio and dia < inicio:
        return False
    if fim and dia > fim:
        return False
    return all(not filtros.get(c) or evento[c] == filtros[c] for c in CAMPOS_EXATOS)


def filtrar(eventos, filtros):
    inicio, fim = (None, None) if periodo_invalido(filtros) else _periodo(filtros)
    datados = [{**e, "quando": datetime.fromisoformat(e["ocorrencia"])} for e in eventos]
    selecionados = [e for e in datados if _atende(e, filtros, inicio, fim)]
    return sorted(selecionados, key=lambda e: e["quando"], reverse=True)
