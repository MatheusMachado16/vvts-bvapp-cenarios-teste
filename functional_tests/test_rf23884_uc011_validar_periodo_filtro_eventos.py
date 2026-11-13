'''
UC011 - Validar o periodo do filtro de eventos

Objetivo: Verificar que o sistema recusa um periodo com a data de inicio
posterior a data de fim, com a mensagem definida, e que o filtro com apenas
uma das datas ou com um unico dia funciona.

Requisito:
- RF23884 - Listagem e filtros de eventos
  (Epic 23766 - Acompanhamento de Eventos Gerados nos Inversores)
  Trecho: "A listagem pode ser filtrada por periodo (data de inicio e data
  de fim)..."
  Regras complementares (nos cenarios, decisoes D14/D18): data de inicio
  posterior a data de fim exibe a mensagem "A data de inicio nao pode ser
  posterior a data de fim." e o filtro nao e aplicado; com apenas uma das
  datas, o filtro vale "a partir de" ou "ate"; o dia da data de fim entra por
  inteiro.

Atores:
- Gestor

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - O usuario "gestor.teste", com perfil Gestor e acesso as usinas "Usina A"
#   e "Usina B", esta autenticado.
# - Os oito eventos da tabela do UC007 estao registrados.
# - A pagina de listagem de eventos esta aberta, sem filtros aplicados, com
#   os eventos E8 a E1 exibidos.


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Periodo invalido (FP): Data de inicio 20/10/2026 e Data de fim 05/10/2026.
# Mensagem esperada: "A data de inicio nao pode ser posterior a data de fim."
#
# Eventos usados nas conferencias (ocorrencia):
#   E1 05/10/2026 09:00 | E2 08/10/2026 14:30 | E3 10/10/2026 11:15
#   E4 12/10/2026 08:00 | E5 12/10/2026 16:45 | E6 15/10/2026 17:30
#   E7 20/10/2026 09:15 | E8 25/10/2026 10:00
#
# A1: so Data de inicio 20/10/2026 -> E8 e E7.
# A2: so Data de fim 08/10/2026 -> E2 e E1.
# A3: Data de inicio 15/10/2026 e Data de fim 15/10/2026 -> E6.


# [FP] - FLUXO PRINCIPAL (data de inicio posterior a data de fim)
# ---------------------------------------------------------------

# O ator informa "20/10/2026" no campo Data de inicio.
#
# O ator informa "05/10/2026" no campo Data de fim.
#
# O ator clica no botao "Buscar".
#
# O sistema valida o periodo e detecta que a data de inicio e posterior a
# data de fim. [RN1] [D14]
#
# O sistema exibe a mensagem "A data de inicio nao pode ser posterior a data
# de fim." e NAO aplica o filtro. [RN1]
#
# O ator verifica que a listagem continua mostrando os mesmos eventos de
# antes do clique (E8 a E1) e que a mensagem de "nenhum evento encontrado"
# nao foi exibida.
#
# O ator corrige a Data de fim para "25/10/2026" e clica em "Buscar".
#
# O sistema valida o periodo, aplica o filtro e exibe E8 e E7, e a mensagem
# de erro deixa de ser exibida. [RN1]


# [A1] - SOMENTE A DATA DE INICIO
# ---------------------------------------------------------------
# Desvio: o ator preenche so o campo Data de inicio.

# O ator informa "20/10/2026" no campo Data de inicio, deixa a Data de fim
# vazia e clica em "Buscar".
#
# O sistema aplica o filtro "a partir de 20/10/2026". [RN2] [D14]
#
# O ator verifica que a lista tem E8 e E7, e que nenhum evento anterior a
# 20/10/2026 aparece.
#
# Retorno: encerra o cenario.


# [A2] - SOMENTE A DATA DE FIM
# ---------------------------------------------------------------
# Desvio: o ator preenche so o campo Data de fim.

# O ator deixa a Data de inicio vazia, informa "08/10/2026" no campo Data de
# fim e clica em "Buscar".
#
# O sistema aplica o filtro "ate 08/10/2026", incluindo o proprio dia 08/10.
# [RN2] [RN3] [D14] [D18]
#
# O ator verifica que a lista tem E2 (08/10/2026 14:30) e E1, e que nenhum
# evento posterior a 08/10/2026 aparece.
#
# Retorno: encerra o cenario.


# [A3] - PERIODO DE UM UNICO DIA
# ---------------------------------------------------------------
# Desvio: a data de inicio e a data de fim sao iguais.

# O ator informa "15/10/2026" nos campos Data de inicio e Data de fim e
# clica em "Buscar".
#
# O sistema aceita o periodo (inicio igual a fim nao e erro) e exibe os
# eventos do dia inteiro. [RN3] [D18]
#
# O ator verifica que a lista tem apenas E6, que ocorreu as 17:30 do dia
# 15/10/2026, ou seja, depois das 00:00 do dia: o dia da data de fim entra
# por inteiro.
#
# Retorno: encerra o cenario.


# [RN1] - INICIO POSTERIOR AO FIM
# ---------------------------------------------------------------

# Se a data de inicio for posterior a data de fim, o sistema exibe a
# mensagem "A data de inicio nao pode ser posterior a data de fim." e nao
# aplica o filtro. [D14]

# [RN2] - APENAS UMA DAS DATAS
# ---------------------------------------------------------------

# Com apenas a data de inicio, o filtro considera os eventos a partir dela;
# com apenas a data de fim, os eventos ate ela. [D14]

# [RN3] - DIA DA DATA DE FIM
# ---------------------------------------------------------------

# O periodo inclui o dia da data de inicio e o dia da data de fim por
# inteiro (ate 23:59:59). [D18]


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Periodo invertido: mensagem exibida, filtro nao aplicado, lista anterior
#   mantida; apos corrigir, E8 e E7.
# A1: E8 e E7. A2: E2 e E1. A3: E6.
#
# Duvidas relacionadas: D14, D18 (ver docs/DUVIDAS.md)
