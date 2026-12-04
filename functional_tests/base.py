from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SENHA_TESTE = "ifpb2026"


class FunctionalTest(StaticLiveServerTestCase):
    databases = set()

    def setUp(self):
        options = webdriver.ChromeOptions()
        self.driver = webdriver.Chrome(options=options)
        self.addCleanup(self.driver.quit)
        self.wait = WebDriverWait(self.driver, 10)

    def entrar(self, usuario):
        self.driver.get(self.live_server_url + "/login/")
        self.wait.until(EC.presence_of_element_located((By.ID, "usuario"))).send_keys(usuario)
        self.driver.find_element(By.ID, "senha").send_keys(SENHA_TESTE)
        self.driver.find_element(By.ID, "botao-entrar").click()
        self.wait.until(EC.presence_of_element_located((By.ID, "usuario-logado")))