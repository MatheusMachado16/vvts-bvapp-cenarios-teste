'''
UC009 - Informar ausencia de eventos para os filtros aplicados

Objetivo: Verificar que o sistema exibe a mensagem "Nenhum evento encontrado
para os filtros aplicados." quando nenhum evento atende aos filtros, e que a
mensagem some quando uma nova busca retorna eventos.

Requisito:
- RF23884 - Listagem e filtros de eventos
  (Epic 23766 - Acompanhamento de Eventos Gerados nos Inversores)
  Trecho: "...exibe somente os eventos que atendem a todos os filtros
  aplicados."
  Regra complementar (nos cenarios, decisao D13): quando nenhum evento
  atende aos filtros, o sistema exibe a mensagem "Nenhum evento encontrado
  para os filtros aplicados."

Atores:
- Gestor

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - O usuario "gestor.teste", com perfil Gestor e acesso as usinas "Usina A"
#   e "Usina B", esta autenticado.
# - Os oito eventos da tabela do UC007 estao registrados (todos em outubro de
#   2026). Nao existe nenhum evento em janeiro de 2020.
# - Nenhum evento de severidade Critico pertence a Usina B.


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Filtros sem resultado (FP): Data de inicio 01/01/2020 e Data de fim
#   31/01/2020.
# Filtros com resultado (A1): Data de inicio 01/10/2026 e Data de fim
#   31/10/2026 (devolve E1 a E8).
# Filtros sem resultado por combinacao (A2): Usina B + severidade Critico.
# Mensagem esperada: "Nenhum evento encontrado para os filtros aplicados."


# [FP] - FLUXO PRINCIPAL
# ---------------------------------------------------------------

# O ator acessa a pagina de listagem de eventos.
#
# O sistema exibe a listagem com os eventos e os campos de filtro.
#
# O ator informa "01/01/2020" no campo Data de inicio.
#
# O ator informa "31/01/2020" no campo Data de fim.
#
# O ator clica no botao "Buscar".
#
# O sistema valida o periodo e procura eventos que atendam aos filtros.
#
# O sistema exibe a mensagem "Nenhum evento encontrado para os filtros
# aplicados." [RN1] [D13]
#
# O ator verifica que nenhuma linha de evento e exibida e que os campos de
# filtro continuam preenchidos com os valores informados.


# [A1] - AJUSTAR O FILTRO APOS A MENSAGEM
# ---------------------------------------------------------------
# Desvio: apos a mensagem do FP, o ator corrige o periodo.

# O ator altera a Data de inicio para "01/10/2026" e a Data de fim para
# "31/10/2026" e clica em "Buscar".
#
# O sistema exibe os eventos do periodo (E8 a E1, do mais recente para o
# mais antigo).
#
# O ator verifica que a mensagem de nenhum evento deixou de ser exibida.
#
# Retorno: encerra o cenario.


# [A2] - COMBINACAO DE FILTROS SEM EVENTOS
# ---------------------------------------------------------------
# Desvio: cada filtro tem eventos, mas a combinacao nao tem.

# O ator seleciona "Usina B" no campo Usina e "Critico" no campo Nivel de
# severidade e clica em "Buscar".
#
# O sistema exibe a mensagem "Nenhum evento encontrado para os filtros
# aplicados." [RN1]
#
# O ator verifica que existem eventos da Usina B (E5 e E8) e eventos
# Critico (E4 e E7) separadamente, mas nenhum que atenda aos dois filtros.
#
# Retorno: encerra o cenario.


# [A3] - MENSAGEM NAO APARECE QUANDO HA EVENTOS
# ---------------------------------------------------------------
# Desvio: busca com resultado.

# O ator seleciona "Usina A" no campo Usina e clica em "Buscar".
#
# O sistema exibe os eventos da Usina A.
#
# O ator verifica que a mensagem de nenhum evento NAO aparece.
#
# Retorno: encerra o cenario.


# [RN1] - MENSAGEM SEM RESULTADO
# ---------------------------------------------------------------

# Quando nenhum evento atende aos filtros aplicados, o sistema exibe a
# mensagem "Nenhum evento encontrado para os filtros aplicados." e nenhuma
# linha de evento. [D13]


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Mensagem exibida, nenhuma linha, filtros mantidos.
# A1:
# - Apos corrigir o periodo, os eventos aparecem e a mensagem some.
# A2:
# - A combinacao Usina B + Critico exibe a mensagem.
# A3:
# - Com resultado, a mensagem nao e exibida.
#
# Duvidas relacionadas: D13 (ver docs/DUVIDAS.md)
