'''
UC001 - Visualizar e exportar gráfico de geração por período

Objetivo: Permitir que o Gestor visualize o gráfico mensal de energia gerada de
uma usina em um ano e o exporte em JPEG ou PDF.

Requisitos:
- RF29677

Ator:
- Gestor
'''

from faker import Faker
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import Select, WebDriverWait

from functional_tests.base import SENHA_TESTE, FunctionalTest

ROUTES = {
    "geracao": "/geracao/",
}

LOCATORS = {
    "seletor_ano": (By.ID, "seletor-ano"),
    "grafico": (By.ID, "grafico"),
    "barras": (By.CSS_SELECTOR, "#grafico .barra"),
}

# MASSA DE GERAÇÃO (kWh por mês; os meses não citados nos cenários são
# preenchidos com Faker("pt_BR") e semente fixa)
# Usina A 2026: jan 1.250,40 | mar 640,25 | dez 1.175,90 (março é o menor)
# Usina A 2025: jan 1.100,00 | mar 980,30


def _registros(usina, ano, fixos, fake):
    return [
        {"usina": usina, "mes": f"{ano}-{mes:02d}",
         "kwh": fixos.get(mes, fake.random_int(80000, 140000) / 100)}
        for mes in range(1, 13)
    ]


class GeracaoGraficoFunctionalTest(FunctionalTest):
    """Testes funcionais do caso de uso UC001 - Gráfico de geração por período."""

    def _url(self, rota):
        return self.live_server_url + ROUTES[rota]

    def _find(self, chave):
        return self.wait.until(EC.presence_of_element_located(LOCATORS[chave]))

    def _massa_gestor_usina_a(self):
        fake = Faker("pt_BR")
        fake.seed_instance(2026)
        geracao = (
            _registros("Usina A", 2025, {1: 1100.00, 3: 980.30}, fake)
            + _registros("Usina A", 2026,
                         {1: 1250.40, 3: 640.25, 12: 1175.90}, fake)
        )
        self.usar_massa(
            usuarios=[{"usuario": "gestor.teste", "senha": SENHA_TESTE,
                       "perfil": "Gestor", "usinas": ["Usina A"]}],
            usinas=[{"nome": "Usina A", "inversores": []}],
            geracao=geracao,
            ano_corrente=2026,
        )

    def _mes(self, numero):
        return self.wait.until(EC.presence_of_element_located((By.ID, f"mes-{numero:02d}")))

    def _barra(self, numero):
        return self.wait.until(EC.presence_of_element_located((By.ID, f"barra-{numero:02d}")))

    def _tooltip(self, numero):
        mes = self.wait.until(
            EC.presence_of_element_located((By.ID, f"mes-{numero:02d}")))
        ActionChains(self.driver).move_to_element(mes).perform()
        tooltip = self.wait.until(
            EC.visibility_of_element_located((By.ID, f"tooltip-{numero:02d}")))
        return tooltip.text

    def test_fp_visualizar_grafico_da_usina_unica(self):
        # [FP] - FLUXO PRINCIPAL
        # O ator "gestor.teste", com perfil Gestor e acesso somente à "Usina A",
        # acessa a tela de visualização gráfica de geração por período. O ano corrente
        # do sistema é 2026 e a Usina A tem energia gerada coletada em todos os meses
        # de 2025 e 2026. [A2] [A6]
        self._massa_gestor_usina_a()
        self.entrar("gestor.teste")
        self.driver.get(self._url("geracao"))

    # O ator verifica que existem o seletor de ano e o gráfico de barras da
    # Usina A, exibido sem precisar selecionar a usina. [RN2]
        self.assertTrue(self._find("seletor_ano").is_displayed())
        self.assertTrue(self._find("grafico").is_displayed())

    # O ator verifica que o ano selecionado é 2026 e que o seletor oferece apenas
    # 2025 e 2026, do primeiro ano com dados (janeiro de 2025) até o ano corrente.
    # [RN3]
        seletor = Select(self._find("seletor_ano"))
        self.assertEqual(seletor.first_selected_option.text, "2026")
        self.assertEqual([o.text for o in seletor.options], ["2025", "2026"])

    # O ator verifica que o gráfico tem 12 barras, de janeiro a dezembro, e que a
    # barra de março é a mais baixa.
        self.assertEqual(
            len(self.driver.find_elements(*LOCATORS["barras"])), 12)
        alturas = {mes: self._barra(mes).size["height"]
                   for mes in range(1, 13)}
        self.assertEqual(min(alturas, key=alturas.get), 3)

    # O ator posiciona o cursor sobre a barra de janeiro e verifica o tooltip
    # "1.250,40 kWh - 01/2026". Repete para março, "640,25 kWh - 03/2026", e para
    # dezembro, "1.175,90 kWh - 12/2026". [RN1]
        self.assertEqual(self._tooltip(1), "1.250,40 kWh - 01/2026")
        self.assertEqual(self._tooltip(3), "640,25 kWh - 03/2026")
        self.assertEqual(self._tooltip(12), "1.175,90 kWh - 12/2026")

    def _selecionar_ano(self, ano):
        Select(self._find("seletor_ano")).select_by_visible_text(str(ano))

    def _esperar_tooltip(self, numero, esperado):
        """Espera o gráfico terminar de atualizar (sem recarregar a página)."""
        espera = WebDriverWait(
            self.driver, 10, ignored_exceptions=(StaleElementReferenceException,))
        espera.until(lambda d: self._tooltip(numero) == esperado)

    def test_a1_alterar_o_ano(self):
        # [A1] - ALTERAR O ANO
        # O ator executa [FP] até a verificação das 12 barras.
        self._massa_gestor_usina_a()
        self.entrar("gestor.teste")
        self.driver.get(self._url("geracao"))
        self.assertEqual(
            len(self.driver.find_elements(*LOCATORS["barras"])), 12)

        # Marca a página: se ela recarregar, a marca some.
        self.driver.execute_script("window.__sem_recarga = true")
        # O ator escolhe 2025 no seletor de ano.
        self._selecionar_ano(2025)

        # O sistema atualiza o gráfico sem recarregar a página. O ator verifica que a
        # aba do navegador não exibe indicador de carregamento, que o seletor mostra
        # 2025 e que existem 12 barras.
        self._esperar_tooltip(1, "1.100,00 kWh - 01/2025")
        self.assertTrue(self.driver.execute_script(
            "return window.__sem_recarga === true"))
        self.assertEqual(self.driver.execute_script(
            "return document.readyState"), "complete")
        seletor = Select(self._find("seletor_ano"))
        self.assertEqual(seletor.first_selected_option.text, "2025")
        self.assertEqual(
            len(self.driver.find_elements(*LOCATORS["barras"])), 12)

        # O ator verifica o tooltip de janeiro, "1.100,00 kWh - 01/2025", e o de
        # março, "980,30 kWh - 03/2025", e não os valores de 2026.
        self.assertEqual(self._tooltip(1), "1.100,00 kWh - 01/2025")
        self.assertEqual(self._tooltip(3), "980,30 kWh - 03/2025")

        # O ator escolhe 2026, depois 2025 e depois 2026 de novo, em sequência. O
        # gráfico final é o de 2026 e o tooltip de janeiro mostra "1.250,40 kWh - 01/2026".
        self._selecionar_ano(2026)
        self._selecionar_ano(2025)
        self._selecionar_ano(2026)
        self._esperar_tooltip(1, "1.250,40 kWh - 01/2026")
        self.assertTrue(self.driver.execute_script(
            "return window.__sem_recarga === true"))

# [A2] - ESCOLHER A USINA
# ---------------------------------------------------------------
# O ator "gestor.duas", com perfil Gestor e acesso à "Usina A", à "Usina B" e
# à "Usina Nova" (sem acesso à "Usina C"), acessa a tela de visualização
# gráfica. As Usinas A e B têm energia gerada coletada em 2026; a Usina Nova
# não tem nenhuma coleta em 2026.

# O ator abre o seletor de usina e verifica que ele oferece Usina A, Usina B e
# Usina Nova, e que Usina C não aparece. Verifica também que o gráfico não é
# exibido enquanto nenhuma usina estiver selecionada. [RN2]

# O ator seleciona "Usina A". O sistema exibe o gráfico de 2026 da Usina A e o
# tooltip de janeiro mostra "1.250,40 kWh - 01/2026".

# O ator seleciona "Usina B". O sistema atualiza o gráfico e o tooltip de
# janeiro mostra "1.100,00 kWh - 01/2026".

# O ator escolhe 2025 no seletor de ano. O seletor de usina continua
# mostrando "Usina B" e o gráfico passa a exibir os dados de 2025 dessa usina.


# [A3] - MESES SEM DADOS
# ---------------------------------------------------------------
# O ator executa [A2] e seleciona a "Usina B" no ano 2026. A Usina B tem dados
# de janeiro a junho de 2026 (1.100,00; 1.300,00; 900,00; 1.500,00; 1.500,00 e
# 1.500,00 kWh) e nenhum dado de julho a dezembro.

# O ator verifica que janeiro a junho têm uma barra cada e que julho a
# dezembro aparecem sem barra e com a indicação "Sem dados" na posição do mês,
# sem mensagem de erro. [RN4]

# O ator posiciona o cursor sobre julho e verifica o tooltip "Sem dados - 07/2026".
# Repete para dezembro, "Sem dados - 12/2026". Posiciona o cursor sobre março e
# verifica "900,00 kWh - 03/2026", sem a indicação "Sem dados".

# O ator seleciona a "Usina Nova". O sistema exibe os 12 meses sem barra e com
# "Sem dados", sem mensagem de erro.


# [A4] - LINHA DE REFERÊNCIA DA MÉDIA
# ---------------------------------------------------------------
# O ator executa [A2] e seleciona a "Usina B". Em 2025 a Usina B gerou, de
# janeiro a dezembro, em kWh: 1.000,00; 1.200,00; 600,00; 1.400,00; 1.300,00;
# 1.500,00; 1.100,00; 1.300,00; 1.200,00; 1.400,00; 1.300,00 e 1.100,00.

# O ator escolhe 2025. O sistema exibe uma linha de referência horizontal
# identificada "Média: 1.200,00 kWh" e posicionada em 1.200,00 na escala do
# eixo vertical. [RN5]

# O ator verifica que estão abaixo da linha janeiro, março, julho e dezembro;
# que fevereiro e setembro (1.200,00) tocam a linha; e que as outras seis
# barras estão acima.

# O ator escolhe 2026, em que a Usina B tem dados só de janeiro a junho. O
# sistema exibe "Média: 1.300,00 kWh" (7.800,00 / 6 meses com dados), e não
# 650,00 kWh. O ator verifica que janeiro e março estão abaixo da linha, que
# fevereiro (1.300,00) toca a linha e que abril, maio e junho estão acima.

# O ator seleciona a "Usina Nova", sem dados em 2026. O sistema não exibe a
# linha de referência e não exibe mensagem de erro.


# [A5] - EXPORTAR O GRÁFICO
# ---------------------------------------------------------------
# O ator "gestor.teste", com acesso à usina "Matureia" (nome sem espaços),
# acessa a tela com o gráfico de 2026 exibido. A pasta de downloads do
# navegador está vazia.

# O ator aciona a exportação, verifica que existem os formatos JPEG e PDF e
# escolhe JPEG. O sistema baixa o arquivo "geracao_Matureia_2026", com a
# extensão do formato JPEG. [RN6]

# O ator abre o arquivo e verifica que ele mostra o gráfico exibido (12 barras
# de 2026), o título, o ano 2026, a usina Matureia e a linha de referência com
# a sua identificação.

# O ator escolhe PDF e verifica o arquivo "geracao_Matureia_2026.pdf", com o
# mesmo conteúdo.

# O ator escolhe 2025 no seletor, aciona a exportação em PDF e verifica que o
# arquivo se chama "geracao_Matureia_2025.pdf" e mostra o ano 2025.

# A equipe de teste interrompe o serviço responsável pela exportação. O ator
# aciona a exportação em JPEG. O sistema exibe "Não foi possível exportar o
# gráfico. Tente novamente.", nenhum arquivo é baixado e o gráfico continua
# exibido.


# [A6] - ACESSO POR PERFIL
# ---------------------------------------------------------------
# Existe um usuário para cada perfil: "operador.teste" (Operador de Usina),
# "tecnico.teste" (Técnico de Manutenção), "tesoureiro.teste" (Tesoureiro),
# "administrador.teste" (Administrador) e "cooperado.teste" (Cooperado).

# O ator entra com "gestor.teste", verifica que o item de menu da visualização
# gráfica está exibido e abre a tela pelo menu. Depois sai, digita o endereço
# da tela no navegador, entra de novo como Gestor e a tela aparece. [RN7]

# Para cada um dos outros usuários, o ator entra e verifica que o item de menu
# não é exibido. Digita o endereço da tela no navegador e verifica que o
# sistema exibe "Você não tem permissão para acessar esta tela." e não mostra
# dados de geração.


# [RN1] - TOOLTIP
# ---------------------------------------------------------------

# Ao passar o cursor sobre uma barra, o sistema exibe o valor exato em kWh e o
# mês/ano; em um mês sem dados, exibe "Sem dados" e o mês/ano.

# [RN2] - USINA
# ---------------------------------------------------------------

# Com acesso a mais de uma usina, a seleção é obrigatória antes de exibir o
# gráfico e o seletor oferece só as usinas do Gestor. Com uma única usina, o
# gráfico aparece direto. [D01] [D02]

# [RN3] - ANO
# ---------------------------------------------------------------

# A tela abre no ano corrente e o seletor oferece os anos desde o primeiro com
# dados coletados até o ano corrente. [D03]

# [RN4] - MESES SEM DADOS
# ---------------------------------------------------------------

# Mês sem dados coletados aparece sem barra e com o texto "Sem dados", sem
# cor ou hachura. Mês com coleta igual a 0 kWh está sem definição. [D04] [D16]

# [RN5] - MÉDIA
# ---------------------------------------------------------------

# Média mensal = soma da energia dos meses com dados / número de meses com
# dados. Sem dados em nenhum mês, a linha não é exibida. [D05] [D06]

# [RN6] - EXPORTAÇÃO
# ---------------------------------------------------------------

# O arquivo contém o gráfico, o título, o ano e a usina, e se chama
# "geracao_<usina>_<ano>". Extensão do JPEG (.jpg ou .jpeg) e nomes de usina
# com espaço ou acento estão sem definição. [D07] [D08]

# [RN7] - ACESSO
# ---------------------------------------------------------------

# Somente o Gestor acessa a funcionalidade; para os demais perfis, o item de
# menu não é exibido e o acesso direto mostra a mensagem de permissão. A
# situação do perfil Administrador aguarda confirmação. [D09] [D10]
