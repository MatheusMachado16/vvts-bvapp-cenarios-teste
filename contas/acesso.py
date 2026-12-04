from config.dados import carregar

PERFIS_EVENTOS = ("Gestor", "Técnico de Manutenção", "Operador de Usina")


def usuario_logado(request):
    nome = request.session.get("usuario")
    return next((u for u in carregar("usuarios") if u["usuario"] == nome), None)


def pode_ver_eventos(usuario):
    return bool(usuario) and usuario["perfil"] in PERFIS_EVENTOS


def menu(request):
    return {"pode_ver_eventos": pode_ver_eventos(usuario_logado(request))}
