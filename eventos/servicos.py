from datetime import datetime


def _data(texto):
    try:
        return datetime.strptime(texto, "%d/%m/%Y").date()
    except ValueError:
        return None


def filtrar(eventos, filtros):
    inicio = _data(filtros.get("data_inicio", ""))
    fim = _data(filtros.get("data_fim", ""))
    resultado = []
    for evento in eventos:
        quando = datetime.fromisoformat(evento["ocorrencia"])
        if inicio and quando.date() < inicio:
            continue
        if fim and quando.date() > fim:
            continue
        if any(filtros.get(c) and evento[c] != filtros[c]
               for c in ("severidade", "inversor", "usina")):
            continue
        resultado.append({**evento, "quando": quando})
    return sorted(resultado, key=lambda e: e["quando"], reverse=True)
