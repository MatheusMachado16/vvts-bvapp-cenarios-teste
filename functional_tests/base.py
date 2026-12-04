import json
import os
import shutil
import tempfile
from pathlib import Path

from django.conf import settings
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.test import override_settings
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SENHA_TESTE = "ifpb2026"


class FunctionalTest(StaticLiveServerTestCase):
    databases = set()

    def setUp(self):
        self.pasta_downloads = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.pasta_downloads, ignore_errors=True)
        options = webdriver.ChromeOptions()
        options.add_experimental_option("prefs", {
            "download.default_directory": str(self.pasta_downloads),
            "download.prompt_for_download": False,
        })
        caminho = os.environ.get("CHROMEDRIVER_PATH")
        service = Service(caminho) if caminho else Service()
        self.driver = webdriver.Chrome(options=options, service=service)
        self.addCleanup(self.driver.quit)
        self.wait = WebDriverWait(self.driver, 10)

    def usar_massa(self, usuarios=None, usinas=None, geracao=None, ano_corrente=None):
        """Copia data/ para uma pasta temporária, troca os arquivos informados
        e aponta o sistema para ela (e para o ano corrente, se informado)."""
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        pasta = Path(temp.name)
        shutil.copytree(settings.DATA_DIR, pasta, dirs_exist_ok=True)
        for nome, conteudo in (("usuarios", usuarios), ("usinas", usinas), ("geracao", geracao)):
            if conteudo is not None:
                (pasta / f"{nome}.json").write_text(
                    json.dumps(conteudo, ensure_ascii=False), encoding="utf-8")
        troca = override_settings(DATA_DIR=pasta, ANO_CORRENTE=ano_corrente)
        troca.enable()
        self.addCleanup(troca.disable)

    def entrar(self, usuario):
        self.driver.get(self.live_server_url + "/login/")
        self.wait.until(EC.presence_of_element_located((By.ID, "usuario"))).send_keys(usuario)
        self.driver.find_element(By.ID, "senha").send_keys(SENHA_TESTE)
        self.driver.find_element(By.ID, "botao-entrar").click()
        self.wait.until(EC.presence_of_element_located((By.ID, "usuario-logado")))