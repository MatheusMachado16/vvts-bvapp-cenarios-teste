'''
UC001 - Visualizar grafico mensal de geracao por ano

Objetivo: Verificar que o Gestor visualiza o grafico de barras com a energia
gerada mes a mes no ano selecionado (por padrao, o ano corrente), consulta o
valor exato de cada mes pelo tooltip e troca de ano sem recarregar a pagina.

Requisito:
- RF29677 - Visualizacao e exportacao grafica de geracao por periodo
  (Epic 23761 - Obtencao dos Valores Gerados nos Inversores)
  Trecho: "...grafico de barras com o total mensal de energia gerada (kWh),
  de janeiro a dezembro, de uma usina em um ano selecionado (por padrao, o
  ano corrente)..."

Atores:
- Gestor

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - O ano corrente do sistema e 2026.
# - O usuario "gestor.teste", com perfil Gestor, esta autenticado.
# - O Gestor tem acesso a uma unica usina: "Usina A" (o caso de mais de uma
#   usina esta no UC002).
# - A Usina A tem energia gerada coletada em todos os meses de 2025 e de
#   2026. A primeira coleta foi em janeiro de 2025.


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Energia gerada pela Usina A, em kWh:
#
#   Mes   | 2026     | 2025
#   ------|----------|---------
#   Jan   | 1.250,40 | 1.100,00
#   Fev   | 1.180,00 | 1.050,00
#   Mar   |   640,25 |   980,30
#   Abr   | 1.320,75 | 1.200,00
#   Mai   | 1.410,10 | 1.260,00
#   Jun   | 1.290,00 | 1.240,00
#   Jul   | 1.355,50 | 1.300,00
#   Ago   | 1.402,00 | 1.310,50
#   Set   | 1.330,80 | 1.280,00
#   Out   | 1.288,45 | 1.190,00
#   Nov   | 1.210,00 | 1.150,00
#   Dez   | 1.175,90 | 1.050,00
#
# Anos que o seletor deve oferecer: 2025 e 2026.
# Meses usados nas conferencias de tooltip: janeiro, marco e dezembro.


# [FP] - FLUXO PRINCIPAL
# ---------------------------------------------------------------

# O ator acessa a tela de visualizacao grafica de geracao por periodo.
#
# O sistema exibe o seletor de ano e o grafico de barras da Usina A, sem
# pedir a selecao de usina (o Gestor tem acesso a uma unica usina). [RN1]
#
# O ator verifica que o ano selecionado ao abrir a tela e 2026, o ano
# corrente. [RN2] [D03]
#
# O ator abre o seletor de ano e verifica que ele oferece 2025 e 2026, os
# anos desde o primeiro com dados ate o ano corrente, e nenhum outro. [RN2]
#
# O ator verifica que o grafico tem 12 barras, uma por mes, de janeiro a
# dezembro, e que a barra de marco e a mais baixa. [RN3]
#
# O ator posiciona o cursor sobre a barra de janeiro.
#
# O sistema exibe um tooltip com o valor exato em kWh e o mes/ano da barra
# (ex.: "1.250,40 kWh - 01/2026"). [RN4]
#
# O ator repete o passo anterior para marco e dezembro e verifica que os
# tooltips mostram "640,25 kWh - 03/2026" e "1.175,90 kWh - 12/2026".


# [A1] - ALTERAR O ANO VISUALIZADO
# ---------------------------------------------------------------
# Desvio: apos a verificacao do grafico de 2026 no FP (antes do passo do
# tooltip), o ator troca o ano.

# O ator abre o seletor de ano e escolhe 2025.
#
# O sistema atualiza o grafico automaticamente. [RN2]
#
# O ator verifica que a pagina nao foi recarregada (a aba do navegador nao
# exibe indicador de carregamento) e que o seletor mostra o ano 2025.
#
# O ator verifica que continuam existindo 12 barras, de janeiro a dezembro.
#
# O ator posiciona o cursor sobre a barra de janeiro.
#
# O sistema exibe o tooltip "1.100,00 kWh - 01/2025". [RN4]
#
# O ator posiciona o cursor sobre a barra de marco e verifica que o tooltip
# mostra "980,30 kWh - 03/2025", e nao os 640,25 kWh de 2026.
#
# Retorno: o ator volta a escolher 2026 e verifica que o grafico volta a
# mostrar os valores de 2026. Encerra o cenario.


# [A2] - TROCAR DE ANO MAIS DE UMA VEZ SEGUIDA
# ---------------------------------------------------------------
# Desvio: apos o A1, o ator continua trocando o ano.

# O ator escolhe 2026, depois 2025, depois 2026 novamente, sem esperar
# manualmente entre as trocas.
#
# O sistema atualiza o grafico a cada escolha, sem recarregar a pagina.
#
# O ator verifica que o grafico final corresponde ao ultimo ano escolhido
# (2026) e que o tooltip de janeiro mostra "1.250,40 kWh - 01/2026".
#
# Retorno: encerra o cenario.


# [RN1] - GRAFICO DA USINA DO GESTOR
# ---------------------------------------------------------------

# O grafico exibe os dados de uma usina por vez. Com acesso a uma unica
# usina, o grafico e exibido direto para ela, sem exigir selecao.
# (Tratamento de mais de uma usina: UC002.) [D02]

# [RN2] - ANO SELECIONADO
# ---------------------------------------------------------------

# Ao abrir a tela, o ano selecionado e o ano corrente. O seletor oferece os
# anos desde o primeiro ano com dados coletados ate o ano corrente. Ao
# alterar o ano, o grafico e atualizado sem recarregar a pagina. [D03]

# [RN3] - UMA BARRA POR MES
# ---------------------------------------------------------------

# O grafico mostra o total mensal de energia gerada (kWh), de janeiro a
# dezembro, com uma barra por mes, para o ano e a usina selecionados.

# [RN4] - TOOLTIP COM VALOR EXATO
# ---------------------------------------------------------------

# Ao passar o cursor sobre uma barra, o sistema exibe o valor exato em kWh
# e o mes/ano correspondente. (Tooltip de mes sem dados: UC003.)


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Ao abrir, a tela mostra 2026 e o grafico da Usina A sem pedir usina.
# - O seletor oferece apenas 2025 e 2026.
# - O grafico tem 12 barras (jan a dez) e cada tooltip mostra o valor em kWh
#   e o mes/ano da tabela de dados.
# A1:
# - A troca para 2025 atualiza o grafico sem recarregar a pagina e os
#   tooltips mostram valores de 2025.
# A2:
# - Trocas seguidas terminam no grafico do ultimo ano escolhido.
#
# Duvidas relacionadas: D02, D03 (ver docs/DUVIDAS.md)
