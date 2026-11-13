'''
UC002 - Filtrar grafico de geracao por usina

Objetivo: Verificar que o Gestor com acesso a mais de uma usina precisa
selecionar a usina antes de o grafico de geracao ser exibido, e que o Gestor
com uma unica usina ve o grafico direto.

Requisito:
- RF29677 - Visualizacao e exportacao grafica de geracao por periodo
  (Epic 23761 - Obtencao dos Valores Gerados nos Inversores)
  Trecho: "...total mensal de energia gerada (kWh)... de uma usina em um ano
  selecionado..."
  Regra complementar (nos cenarios, decisao D01/D02): a selecao da usina e
  obrigatoria quando o Gestor tem acesso a mais de uma usina; com uma unica
  usina, o grafico e exibido direto.

Atores:
- Gestor com acesso a mais de uma usina
- Gestor com acesso a uma unica usina

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - O ano corrente do sistema e 2026.
# - Existem tres usinas cadastradas: "Usina A", "Usina B" e "Usina C".
# - O usuario "gestor.duas", com perfil Gestor, tem acesso a Usina A e a
#   Usina B (nao tem acesso a Usina C) e esta autenticado.
# - O usuario "gestor.uma", com perfil Gestor, tem acesso somente a Usina A.
# - As Usinas A, B e C tem energia gerada coletada em 2026.


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Energia gerada em janeiro de 2026 (kWh), usada para diferenciar os graficos:
#
#   Usina   | Jan/2026
#   --------|----------
#   Usina A | 1.250,40
#   Usina B |   890,00
#   Usina C | 2.000,00
#
# Usinas que o seletor deve oferecer a "gestor.duas": Usina A e Usina B.


# [FP] - FLUXO PRINCIPAL (Gestor com acesso a mais de uma usina)
# ---------------------------------------------------------------

# O ator "gestor.duas" acessa a tela de visualizacao grafica de geracao por
# periodo.
#
# O sistema exibe o seletor de usina e o seletor de ano.
#
# O ator abre o seletor de usina e verifica que ele oferece Usina A e
# Usina B, e que a Usina C nao aparece. [RN1]
#
# O ator verifica que o grafico NAO e exibido enquanto nenhuma usina estiver
# selecionada. [RN1]
#
# O ator seleciona "Usina A" no seletor de usina.
#
# O sistema exibe o grafico de barras da Usina A, no ano corrente (2026).
#
# O ator posiciona o cursor sobre a barra de janeiro e verifica que o
# tooltip mostra "1.250,40 kWh - 01/2026".
#
# O ator seleciona "Usina B" no seletor de usina. [A2]
#
# O sistema atualiza o grafico para os dados da Usina B.
#
# O ator posiciona o cursor sobre a barra de janeiro e verifica que o
# tooltip mostra "890,00 kWh - 01/2026".


# [A1] - GESTOR COM ACESSO A UMA UNICA USINA
# ---------------------------------------------------------------
# Desvio: logo no primeiro passo do FP, com outro usuario.

# O ator "gestor.uma" acessa a tela de visualizacao grafica de geracao por
# periodo.
#
# O sistema exibe o grafico da Usina A diretamente, sem exigir a selecao de
# usina. [RN2] [D02]
#
# O ator verifica que o grafico exibido e da Usina A (tooltip de janeiro:
# "1.250,40 kWh - 01/2026").
#
# Retorno: encerra o cenario.


# [A2] - TROCAR O ANO COM A USINA JA SELECIONADA
# ---------------------------------------------------------------
# Desvio: apos a selecao da Usina B no FP.

# O ator escolhe o ano 2025 no seletor de ano.
#
# O sistema atualiza o grafico mantendo a Usina B selecionada.
#
# O ator verifica que o seletor de usina continua mostrando "Usina B" e que
# o grafico passa a exibir os dados de 2025 da Usina B.
#
# Retorno: encerra o cenario.


# [RN1] - SELECAO OBRIGATORIA COM MAIS DE UMA USINA
# ---------------------------------------------------------------

# Quando o Gestor tem acesso a mais de uma usina, a selecao da usina e
# obrigatoria antes de exibir o grafico. O seletor oferece apenas as usinas
# as quais o Gestor tem acesso. [D01]

# [RN2] - EXIBICAO DIRETA COM UMA USINA
# ---------------------------------------------------------------

# Quando o Gestor tem acesso a uma unica usina, o grafico e exibido
# diretamente para essa usina, sem exigir selecao. [D02]


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Sem usina selecionada, nenhum grafico e exibido.
# - O seletor oferece so Usina A e Usina B.
# - Ao selecionar uma usina, o grafico mostra os dados dela (tooltips de
#   janeiro: 1.250,40 kWh para a Usina A e 890,00 kWh para a Usina B).
# A1:
# - O grafico da Usina A aparece direto, sem selecao.
# A2:
# - A troca de ano preserva a usina selecionada.
#
# Duvidas relacionadas: D01, D02 (ver docs/DUVIDAS.md)
