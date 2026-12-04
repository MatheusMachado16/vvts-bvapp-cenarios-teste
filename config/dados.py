import json

from django.conf import settings


def carregar(nome):
    with open(settings.DATA_DIR / f"{nome}.json", encoding="utf-8") as arquivo:
        return json.load(arquivo)
