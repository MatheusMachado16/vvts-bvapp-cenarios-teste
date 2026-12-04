'''
UC002 - Listar e filtrar eventos dos inversores

Objetivo: Permitir que o Gestor, o Técnico de Manutenção e o Operador de Usina
listem os eventos gerados nos inversores das usinas a que têm acesso e os
filtrem por período, nível de severidade, inversor e usina.

Requisitos:
- RF23884

Ator:
- Gestor
- Técnico de Manutenção
- Operador de Usina
'''
# MASSA DE EVENTOS (usada em todos os fluxos)
# ---------------------------------------------------------------
# Inversor | Usina   | Ocorrência       | Tipo   | Descrição              | Severidade
# E1 INV-A1 | Usina A | 05/10/2026 09:00 | Aviso  | Reinicialização        | Informação
# E2 INV-A1 | Usina A | 08/10/2026 14:30 | Alarme | Tensão acima do limite | Alerta
# E3 INV-A2 | Usina A | 10/10/2026 11:15 | Alarme | Sobretensão            | Alerta
# E4 INV-A1 | Usina A | 12/10/2026 08:00 | Falha  | Falha de comunicação   | Crítico
# E5 INV-B1 | Usina B | 12/10/2026 16:45 | Alarme | Sobretensão            | Alerta
# E6 INV-A1 | Usina A | 15/10/2026 17:30 | Alarme | Sobretensão            | Alerta
# E7 INV-A1 | Usina A | 20/10/2026 09:15 | Falha  | Falha de comunicação   | Crítico
# E8 INV-B1 | Usina B | 25/10/2026 10:00 | Aviso  | Reinicialização        | Informação
# A Usina A tem os inversores INV-A1 e INV-A2; a Usina B tem o INV-B1. O
# evento E2 foi registrado no sistema depois do E8, embora tenha ocorrido antes.

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import (
    StaleElementReferenceException, WebDriverException,)

import json
import shutil
import tempfile
from pathlib import Path
from datetime import datetime

from django.conf import settings
from django.test import override_settings
from faker import Faker

from functional_tests.base import FunctionalTest

ROUTES = {
    "listar": "/eventos/",
}

LOCATORS = {
    "filtro_data_inicio": (By.ID, "filtro-data-inicio"),
    "filtro_data_fim": (By.ID, "filtro-data-fim"),
    "filtro_severidade": (By.ID, "filtro-severidade"),
    "filtro_inversor": (By.ID, "filtro-inversor"),
    "filtro_usina": (By.ID, "filtro-usina"),
    "btn_buscar": (By.ID, "botao-buscar"),
    "lista_eventos": (By.ID, "lista-eventos"),
    "cabecalho_lista": (By.CSS_SELECTOR, "#lista-eventos thead"),
    "linhas_lista": (By.CSS_SELECTOR, "#lista-eventos tbody tr"),
    "erro_periodo": (By.ID, "mensagem-erro-periodo"),
    "sem_resultado": (By.ID, "mensagem-sem-resultado"),
    "menu_eventos": (By.ID, "menu-eventos"),
    "sem_permissao": (By.ID, "mensagem-permissao"),
    "usuario_logado": (By.ID, "usuario-logado"),
    "proxima": (By.ID, "pagina-proxima"),
    "anterior": (By.ID, "pagina-anterior"),
}

def _pagina_trocou(elemento):
    def _condicao(driver):
        try:
            elemento.is_enabled()
            return False
        except (StaleElementReferenceException, WebDriverException):
            return True
    return _condicao


class ListarEventosFunctionalTest(FunctionalTest):
    """Testes funcionais do caso de uso UC002 - Listar e filtrar eventos."""

    def _url(self, rota):
        return self.live_server_url + ROUTES[rota]

    def _find(self, chave):
        return self.wait.until(EC.presence_of_element_located(LOCATORS[chave]))

    def _click(self, chave):
        self.wait.until(EC.element_to_be_clickable(LOCATORS[chave])).click()

    def _fill_text(self, chave, valor):
        campo = self._find(chave)
        campo.clear()
        campo.send_keys(valor)

    def _select(self, chave, texto):
        Select(self._find(chave)).select_by_visible_text(texto)

    def _linhas(self):
        return self.driver.find_elements(*LOCATORS["linhas_lista"])

    def _buscar(self):
        pagina = self.driver.find_element(By.TAG_NAME, "html")
        self._click("btn_buscar")
        self.wait.until(_pagina_trocou(pagina))
        self._find("lista_eventos")

    def _celulas(self):
        return [
            [celula.text for celula in linha.find_elements(By.TAG_NAME, "td")]
            for linha in self._linhas()
        ]

    def test_fp_listar_com_todos_os_filtros(self):
        # [FP] - FLUXO PRINCIPAL (todos os filtros combinados)
        # O ator "gestor.teste", com perfil Gestor e acesso à Usina A e à Usina B,
        self.entrar("gestor.teste")
        self.driver.get(self._url("listar"))
    # acessa a página de listagem de eventos. Nenhum filtro está aplicado. [A7]

    # O ator verifica que existem a listagem e os campos de filtro "Data de
    # início", "Data de fim", "Nível de severidade", "Inversor" e "Usina", além do
    # botão "Buscar". Para cada evento listado, verifica o ID do inversor, a
    # Usina, a data e hora de ocorrência, o Tipo, a Descrição e o Nível de
    # severidade. [RN1]
        for chave in ("lista_eventos", "filtro_data_inicio", "filtro_data_fim",
                      "filtro_severidade", "filtro_inversor", "filtro_usina",
                      "btn_buscar"):
            self.assertTrue(self._find(chave).is_displayed(), chave)
        eventos = self._celulas()
        self.assertTrue(eventos)
        for campos in eventos:
            self.assertEqual(len(campos), 6)
            self.assertTrue(all(campos), campos)

    # O ator informa "01/10/2026" em Data de início e "18/10/2026" em Data de fim,
    # seleciona "Alerta" em Nível de severidade, "Usina A" em Usina e "INV-A1" em
    # Inversor, e clica em "Buscar". [A4]
        self._fill_text("filtro_data_inicio", "01/10/2026")
        self._fill_text("filtro_data_fim", "18/10/2026")
        self._select("filtro_severidade", "Alerta")
        self._select("filtro_usina", "Usina A")
        self._select("filtro_inversor", "INV-A1")
        self._buscar()

    # O sistema valida os filtros e aplica todos em conjunto. [RN2]

    # O ator verifica que a lista contém E6 (15/10/2026 17:30) e E2 (08/10/2026
    # 14:30), nessa ordem, e que E1, E3, E4, E5, E7 e E8 não aparecem. [RN3]
        self.assertEqual(self._celulas(), [
            ["INV-A1", "Usina A", "15/10/2026 17:30", "Alarme",
             "Sobretensão", "Alerta"],
            ["INV-A1", "Usina A", "08/10/2026 14:30", "Alarme",
             "Tensão acima do limite", "Alerta"],
        ])

    def _ocorrencias(self):
        return [campos[2] for campos in self._celulas()]

    def test_a1_filtrar_por_um_unico_campo(self):
        # [A1] - FILTRAR POR UM ÚNICO CAMPO
        # O ator executa [FP] até a verificação dos campos.
        self.entrar("gestor.teste")
        self.driver.get(self._url("listar"))

    # O ator seleciona "Usina B" em Usina e clica em "Buscar". O sistema exibe
    # somente E8 e E5, nessa ordem.
        self._select("filtro_usina", "Usina B")
        self._buscar()
        self.assertEqual(self._ocorrencias(),
                         ["25/10/2026 10:00", "12/10/2026 16:45"])

    # O ator limpa o filtro anterior, seleciona "INV-A2" em Inversor e clica em
    # "Buscar". O sistema exibe somente E3.
        self._select("filtro_usina", "Todas")
        self._select("filtro_inversor", "INV-A2")
        self._buscar()
        self.assertEqual(self._ocorrencias(), ["10/10/2026 11:15"])

    # O ator limpa o filtro anterior e abre o campo Nível de severidade. Verifica
    # que ele oferece Informação, Alerta e Crítico. Seleciona "Crítico" e clica em
    # "Buscar". O sistema exibe somente E7 e E4, nessa ordem. [RN1]
        self._select("filtro_inversor", "Todos")
        opcoes = [o.text for o in Select(
            self._find("filtro_severidade")).options]
        self.assertEqual(opcoes, ["Todos", "Informação", "Alerta", "Crítico"])
        self._select("filtro_severidade", "Crítico")
        self._buscar()
        self.assertEqual(self._ocorrencias(),
                         ["20/10/2026 09:15", "12/10/2026 08:00"])

    def test_a2_combinar_dois_filtros_e_alterar(self):
        # [A2] - COMBINAR DOIS FILTROS E ALTERAR FILTROS
        # O ator executa [FP].
        self.test_fp_listar_com_todos_os_filtros()

    # O ator troca o Nível de severidade de "Alerta" para "Crítico", mantém os
    # demais filtros e clica em "Buscar". O sistema exibe somente E4: E7 não
    # aparece porque ocorreu em 20/10/2026, fora do período de 01/10 a 18/10.
        self._select("filtro_severidade", "Crítico")
        self._buscar()
        self.assertEqual(self._ocorrencias(), ["12/10/2026 08:00"])

    # O ator limpa todos os filtros, seleciona "Usina A" em Usina e "Alerta" em
    # Nível de severidade e clica em "Buscar". O sistema exibe E6, E3 e E2, nessa
    # ordem, e E5 (Alerta, mas da Usina B) não aparece.
        self._fill_text("filtro_data_inicio", "")
        self._fill_text("filtro_data_fim", "")
        self._select("filtro_inversor", "Todos")
        self._select("filtro_usina", "Usina A")
        self._select("filtro_severidade", "Alerta")
        self._buscar()
        self.assertEqual(self._ocorrencias(), [
            "15/10/2026 17:30", "10/10/2026 11:15", "08/10/2026 14:30",
        ])

    def test_a3_buscar_sem_filtros_e_conferir_ordem(self):
        # [A3] - BUSCAR SEM FILTROS E CONFERIR A ORDEM
        # O ator executa [FP] até a verificação dos campos.
        self.entrar("gestor.teste")
        self.driver.get(self._url("listar"))

    # O ator clica em "Buscar" sem preencher nenhum filtro. O sistema exibe todos
    # os eventos das usinas do Gestor, do mais recente para o mais antigo: E8, E7,
    # E6, E5, E4, E3, E2 e E1, distribuídos em páginas se houver paginação. [RN2]
    # [A6]
        self._buscar()
        ocorrencias = self._ocorrencias()
        self.assertEqual(ocorrencias, [
            "25/10/2026 10:00", "20/10/2026 09:15", "15/10/2026 17:30",
            "12/10/2026 16:45", "12/10/2026 08:00", "10/10/2026 11:15",
            "08/10/2026 14:30", "05/10/2026 09:00",
        ])

    # O ator verifica que E5 (12/10/2026 16:45) aparece antes de E4 (12/10/2026
    # 08:00), pois o horário decide a ordem dentro do mesmo dia. [RN3]
        self.assertLess(ocorrencias.index("12/10/2026 16:45"),
                        ocorrencias.index("12/10/2026 08:00"))

    # O ator verifica que E2 aparece depois de E3 e antes de E1, apesar de ter sido
    # registrado depois de E8: a ordem usa a data e hora de ocorrência, não a de
    # registro. [RN3]
        self.assertLess(ocorrencias.index("10/10/2026 11:15"),
                        ocorrencias.index("08/10/2026 14:30"))
        self.assertLess(ocorrencias.index("08/10/2026 14:30"),
                        ocorrencias.index("05/10/2026 09:00"))

    def _periodo(self, inicio, fim):
        self._fill_text("filtro_data_inicio", inicio)
        self._fill_text("filtro_data_fim", fim)
        self._buscar()

    def test_a4_filtrar_por_periodo(self):
        # [A4] - FILTRAR POR PERÍODO
        # O ator executa [FP] até a verificação dos campos.
        self.entrar("gestor.teste")
        self.driver.get(self._url("listar"))

    # O ator informa "08/10/2026" em Data de início e "15/10/2026" em Data de fim e
    # clica em "Buscar". O sistema exibe E6, E5, E4, E3 e E2, nessa ordem,
    # incluindo os dias 08/10 e 15/10 por inteiro. [RN4]
        self._periodo("08/10/2026", "15/10/2026")
        self.assertEqual(self._ocorrencias(), [
            "15/10/2026 17:30", "12/10/2026 16:45", "12/10/2026 08:00",
            "10/10/2026 11:15", "08/10/2026 14:30"])

    # O ator informa só Data de início "20/10/2026" e clica em "Buscar". O sistema
    # exibe E8 e E7, e nenhum evento anterior a 20/10/2026.
        self._periodo("20/10/2026", "")
        self.assertEqual(self._ocorrencias(),
                         ["25/10/2026 10:00", "20/10/2026 09:15"])

    # O ator informa só Data de fim "08/10/2026" e clica em "Buscar". O sistema
    # exibe E2 (14:30 do dia 08/10) e E1, e nenhum evento posterior.
        self._periodo("", "08/10/2026")
        self.assertEqual(self._ocorrencias(),
                         ["08/10/2026 14:30", "05/10/2026 09:00"])

    # O ator informa "15/10/2026" em Data de início e em Data de fim. O sistema
    # aceita o período e exibe somente E6, ocorrido às 17:30 desse dia.
        self._periodo("15/10/2026", "15/10/2026")
        self.assertEqual(self._ocorrencias(), ["15/10/2026 17:30"])

    # O ator informa "20/10/2026" em Data de início e "05/10/2026" em Data de fim e
    # clica em "Buscar". O sistema exibe a mensagem "A data de início não pode ser
    # posterior à data de fim." e não aplica o filtro. O ator verifica que a
    # listagem continua com os mesmos eventos de antes do clique (E8 a E1) e que a
    # mensagem de ausência de eventos não aparece. [RN4]
        self.driver.get(self._url("listar"))
        antes = self._ocorrencias()
        self.assertEqual(len(antes), 8)
        self._periodo("20/10/2026", "05/10/2026")
        self.assertEqual(self._find("erro_periodo").text,
                         "A data de início não pode ser posterior à data de fim.")
        self.assertEqual(self._ocorrencias(), antes)
        self.assertFalse(self.driver.find_elements(*LOCATORS["sem_resultado"]))

    # O ator corrige Data de fim para "25/10/2026" e clica em "Buscar". O sistema
    # exibe E8 e E7 e a mensagem de erro deixa de aparecer.
        self._periodo("20/10/2026", "25/10/2026")
        self.assertEqual(self._ocorrencias(),
                         ["25/10/2026 10:00", "20/10/2026 09:15"])
        self.assertFalse(self.driver.find_elements(*LOCATORS["erro_periodo"]))

    def test_a5_busca_sem_resultado(self):
        # [A5] - BUSCA SEM RESULTADO
        # O ator executa [FP] até a verificação dos campos.
        self.entrar("gestor.teste")
        self.driver.get(self._url("listar"))
        mensagem = "Nenhum evento encontrado para os filtros aplicados."

    # O ator informa "01/01/2020" em Data de início e "31/01/2020" em Data de fim e
    # clica em "Buscar". O sistema exibe a mensagem "Nenhum evento encontrado para
    # os filtros aplicados.", nenhuma linha de evento, e os campos de filtro
    # continuam preenchidos. [RN5]
        self._periodo("01/01/2020", "31/01/2020")
        self.assertEqual(self._find("sem_resultado").text, mensagem)
        self.assertEqual(self._linhas(), [])
        self.assertEqual(self._find(
            "filtro_data_inicio").get_attribute("value"), "01/01/2020")
        self.assertEqual(self._find(
            "filtro_data_fim").get_attribute("value"), "31/01/2020")

    # O ator altera o período para 01/10/2026 a 31/10/2026 e clica em "Buscar". O
    # sistema exibe E8, E7, E6, E5, E4, E3, E2 e E1, e a mensagem deixa de
    # aparecer.
        self._periodo("01/10/2026", "31/10/2026")
        self.assertEqual(len(self._linhas()), 8)
        self.assertFalse(self.driver.find_elements(*LOCATORS["sem_resultado"]))

    # O ator seleciona "Usina B" em Usina e "Crítico" em Nível de severidade e clica
    # em "Buscar". O sistema exibe a mensagem "Nenhum evento encontrado para os
    # filtros aplicados.": existem eventos da Usina B (E5 e E8) e Críticos (E4 e
    # E7), mas nenhum que atenda aos dois filtros.
        self._select("filtro_usina", "Usina B")
        self._select("filtro_severidade", "Crítico")
        self._buscar()
        self.assertEqual(self._find("sem_resultado").text, mensagem)
        self.assertEqual(self._linhas(), [])

    def _massa_paginacao(self):
        """Copia data/ para uma pasta temporária e completa 25 eventos."""
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        pasta = Path(temp.name)
        shutil.copytree(settings.DATA_DIR, pasta, dirs_exist_ok=True)
        fake = Faker("pt_BR")
        fake.seed_instance(2026)
        eventos = json.loads(
            (pasta / "eventos.json").read_text(encoding="utf-8"))
        for n in range(17):
            usina, inversor = (
                "Usina A", "INV-A1") if n < 12 else ("Usina B", "INV-B1")
            hora = fake.random_int(0, 23)
            eventos.append({
                "id": f"G{n}", "inversor": inversor, "usina": usina,
                "ocorrencia": f"2026-09-{n + 1:02d}T{hora:02d}:00",
                "tipo": "Aviso", "descricao": fake.sentence(nb_words=3),
                "severidade": "Informação"})
        (pasta / "eventos.json").write_text(json.dumps(eventos), encoding="utf-8")
        troca = override_settings(DATA_DIR=pasta)
        troca.enable()
        self.addCleanup(troca.disable)

    def _navegar(self, chave):
        pagina = self.driver.find_element(By.TAG_NAME, "html")
        self._click(chave)
        self.wait.until(_pagina_trocou(pagina))
        self._find("lista_eventos")

    def _datas(self):
        return [datetime.strptime(t, "%d/%m/%Y %H:%M") for t in self._ocorrencias()]

    def test_a6_navegar_entre_paginas(self):
        self._massa_paginacao()
    # [A6] - NAVEGAR ENTRE PÁGINAS
    # O ator executa [A3]. A massa tem mais eventos que o tamanho da página (por
    # exemplo, se a página tiver 10, usar 25 eventos em três páginas; o tamanho
    # real não está definido).
        self.entrar("gestor.teste")
        self.driver.get(self._url("listar"))
        self._buscar()

    # O ator verifica que a primeira página mostra os eventos mais recentes, com
    # o controle de navegação entre páginas. [RN6]
        primeira = self._ocorrencias()
        datas_primeira = self._datas()
        self.assertEqual(len(primeira), 10)
        self.assertEqual(primeira[0], "25/10/2026 10:00")
        self.assertTrue(self._find("proxima").is_displayed())

    # O ator clica em próxima página. O sistema mostra os eventos seguintes: o
    # primeiro é mais antigo que o último da página anterior e nenhum evento se
    # repete. O ator clica em página anterior e a primeira página volta com os
    # mesmos eventos.
        self._navegar("proxima")
        self.assertLess(self._datas()[0], datas_primeira[-1])
        self.assertFalse(set(primeira) & set(self._ocorrencias()))
        self._navegar("anterior")
        self.assertEqual(self._ocorrencias(), primeira)

    # O ator seleciona "Usina A" em Usina e clica em "Buscar". As páginas passam a
    # mostrar só eventos da Usina A, e o filtro continua aplicado ao navegar.
        self._select("filtro_usina", "Usina A")
        self._buscar()
        self.assertEqual({c[1] for c in self._celulas()}, {"Usina A"})
        ultima_anterior = self._datas()[-1]
        self._navegar("proxima")
        self.assertEqual({c[1] for c in self._celulas()}, {"Usina A"})

    # O ator vai até a última página. Ela mostra os eventos mais antigos, pode ter
    # menos eventos que as anteriores e o controle não avança além dela.
        self.assertEqual(len(self._linhas()), 8)
        self.assertLess(self._datas()[0], ultima_anterior)
        self.assertFalse(self.driver.find_elements(*LOCATORS["proxima"]))

    # O ator aplica filtros que devolvem menos eventos que o tamanho da página. O
    # sistema mostra todos em uma única página, sem página seguinte. Se o controle
    # aparece nesse caso não está definido. [D17]
        self._select("filtro_usina", "Usina B")
        self._buscar()
        self.assertEqual(len(self._linhas()), 7)
        self.assertFalse(self.driver.find_elements(*LOCATORS["proxima"]))

    def _trocar_usuario(self, usuario):
        self.driver.delete_all_cookies()
        self.entrar(usuario)

    def _abrir_pelo_menu(self):
        self._click("menu_eventos")
        self._find("lista_eventos")

    def _usinas_oferecidas(self):
        opcoes = Select(self._find("filtro_usina")).options
        return [o.text for o in opcoes if o.text != "Todas"]

    def test_a7_acesso_por_perfil(self):
        # [A7] - ACESSO POR PERFIL
        # Existem usuários "gestor.teste" (Gestor, Usinas A e B), "tecnico.teste"
        # (Técnico de Manutenção, Usina A), "operador.teste" (Operador de Usina,
        # Usina B), "tesoureiro.teste" (Tesoureiro), "administrador.teste"
        # (Administrador) e "cooperado.teste" (Cooperado).

        # O ator entra com "gestor.teste", verifica que o item de menu da listagem
        # está exibido e abre a listagem. Aparecem E1 a E8 e o filtro Usina oferece
        # Usina A e Usina B. Ele seleciona "Usina B" e clica em "Buscar": aparecem só
        # E8 e E5. [RN7]
        self.entrar("gestor.teste")
        self._abrir_pelo_menu()
        self.assertEqual(len(self._linhas()), 8)
        self.assertEqual(self._usinas_oferecidas(), ["Usina A", "Usina B"])
        self._select("filtro_usina", "Usina B")
        self._buscar()
        self.assertEqual(self._ocorrencias(), [
                         "25/10/2026 10:00", "12/10/2026 16:45"])

    # O ator entra com "tecnico.teste" e abre a listagem pelo menu. Aparecem só E1,
    # E2, E3, E4, E6 e E7 (Usina A), e o filtro Usina oferece somente Usina A.
        self._trocar_usuario("tecnico.teste")
        self._abrir_pelo_menu()
        self.assertEqual(self._ocorrencias(), [
            "20/10/2026 09:15", "15/10/2026 17:30", "12/10/2026 08:00",
            "10/10/2026 11:15", "08/10/2026 14:30", "05/10/2026 09:00"])
        self.assertEqual(self._usinas_oferecidas(), ["Usina A"])

    # O ator entra com "operador.teste" e abre a listagem pelo menu. Aparecem só E5
    # e E8 (Usina B), e o filtro Usina oferece somente Usina B.
        self._trocar_usuario("operador.teste")
        self._abrir_pelo_menu()
        self.assertEqual(self._ocorrencias(), [
                         "25/10/2026 10:00", "12/10/2026 16:45"])
        self.assertEqual(self._usinas_oferecidas(), ["Usina B"])

    # Para "tesoureiro.teste", "administrador.teste" e "cooperado.teste", o ator
    # entra e verifica que o item de menu da listagem não é exibido. Digita o
    # endereço da listagem no navegador e verifica que o sistema exibe "Você não
    # tem permissão para acessar esta tela." e não mostra nenhum evento.
        for usuario in ("tesoureiro.teste", "administrador.teste", "cooperado.teste"):
            with self.subTest(usuario=usuario):
                self._trocar_usuario(usuario)
                self.assertFalse(self.driver.find_elements(
                    *LOCATORS["menu_eventos"]))
                self.driver.get(self._url("listar"))
                self.assertEqual(self._find("sem_permissao").text,
                                 "Você não tem permissão para acessar esta tela.")
                self.assertEqual(self._linhas(), [])

# [RN1] - CAMPOS DA LISTAGEM
# ---------------------------------------------------------------

# Cada evento mostra: ID do inversor, Usina, Data e hora de ocorrência, Tipo,
# Descrição e Nível de severidade (Informação, Alerta ou Crítico). [D11]

# [RN2] - FILTROS
# ---------------------------------------------------------------

# A listagem pode ser filtrada por período, nível de severidade, inversor e
# usina. Os filtros são opcionais e combináveis (E, não OU), e sem filtros
# aparecem todos os eventos das usinas do usuário. [D14]

# [RN3] - ORDEM
# ---------------------------------------------------------------

# Os eventos aparecem do mais recente para o mais antigo, pela data e hora de
# ocorrência, e não pela de registro. [D12]

# [RN4] - PERÍODO
# ---------------------------------------------------------------

# Data de início posterior à de fim: mensagem e filtro não aplicado. Com só
# uma das datas, vale "a partir de" ou "até". O dia da data de fim entra por
# inteiro, até 23:59:59. [D14] [D18]

# [RN5] - SEM RESULTADO
# ---------------------------------------------------------------

# Sem eventos para os filtros aplicados, o sistema exibe "Nenhum evento
# encontrado para os filtros aplicados." [D13]

# [RN6] - PAGINAÇÃO
# ---------------------------------------------------------------

# A listagem é paginada, com controle de navegação, no mesmo padrão da consulta
# histórica de medições. O tamanho da página não está definido. [D17]

# [RN7] - ACESSO
# ---------------------------------------------------------------

# Gestor, Técnico de Manutenção e Operador de Usina acessam e veem só os
# eventos das usinas a que têm acesso. Os demais perfis não veem o item de
# menu e, no acesso direto, recebem a mensagem de permissão. [D10] [D15]