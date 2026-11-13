'''
UC008 - Exibir eventos em ordem cronologica decrescente

Objetivo: Verificar que a listagem mostra os eventos do mais recente para o
mais antigo, pela data e hora de ocorrencia, com e sem filtros.

Requisito:
- RF23884 - Listagem e filtros de eventos
  (Epic 23766 - Acompanhamento de Eventos Gerados nos Inversores)
  Trecho: "Os eventos sao exibidos do mais recente para o mais antigo, pela
  data e hora de ocorrencia."

Atores:
- Gestor

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - O usuario "gestor.teste", com perfil Gestor e acesso as usinas "Usina A"
#   e "Usina B", esta autenticado.
# - Os oito eventos da tabela de dados estao registrados no sistema.
# - O evento E2 foi registrado no sistema DEPOIS do evento E8 (registro
#   tardio), embora tenha ocorrido antes dele.
# - Nenhum filtro esta aplicado e nenhuma opcao de ordenacao foi alterada.


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Eventos (data e hora de ocorrencia):
#
#   Ev | Usina   | Ocorrencia
#   ---|---------|-----------------
#   E1 | Usina A | 05/10/2026 09:00
#   E2 | Usina A | 08/10/2026 14:30  (registrado depois do E8)
#   E3 | Usina A | 10/10/2026 11:15
#   E4 | Usina A | 12/10/2026 08:00
#   E5 | Usina B | 12/10/2026 16:45
#   E6 | Usina A | 15/10/2026 17:30
#   E7 | Usina A | 20/10/2026 09:15
#   E8 | Usina B | 25/10/2026 10:00
#
# Ordem esperada sem filtro: E8, E7, E6, E5, E4, E3, E2, E1.
# Filtro do A1: Data de inicio 08/10/2026 e Data de fim 15/10/2026.
# Ordem esperada com esse filtro: E6, E5, E4, E3, E2.


# [FP] - FLUXO PRINCIPAL
# ---------------------------------------------------------------

# O ator acessa a pagina de listagem de eventos, sem preencher filtros e sem
# alterar nenhuma opcao de ordenacao.
#
# O sistema exibe os eventos do mais recente para o mais antigo, pela data e
# hora de ocorrencia. [RN1] [D12]
#
# O ator verifica que a primeira linha e E8 (25/10/2026 10:00) e que a
# ultima e E1 (05/10/2026 09:00).
#
# O ator verifica a ordem completa: E8, E7, E6, E5, E4, E3, E2, E1.
#
# O ator verifica que E5 (12/10/2026 16:45) aparece antes de E4
# (12/10/2026 08:00): no mesmo dia, o horario decide a ordem. [RN2]
#
# O ator verifica que E2 aparece depois de E3 e antes de E1, apesar de ter
# sido registrado depois de E8: a ordem usa a data e hora de OCORRENCIA, e
# nao a de registro. [RN1] [D12]


# [A1] - ORDEM APOS APLICAR FILTRO
# ---------------------------------------------------------------
# Desvio: depois do FP, o ator aplica um filtro de periodo.

# O ator informa "08/10/2026" no campo Data de inicio e "15/10/2026" no
# campo Data de fim e clica em "Buscar".
#
# O sistema exibe somente os eventos do periodo, incluindo os dos dias 08/10
# e 15/10 por inteiro. [D18]
#
# O ator verifica que a ordem decrescente se mantem nos resultados: E6, E5,
# E4, E3, E2.
#
# Retorno: encerra o cenario.


# [A2] - ORDEM EM OUTRA PAGINA
# ---------------------------------------------------------------
# Desvio: com mais eventos do que cabem em uma pagina (ver UC012).

# O ator navega para a pagina seguinte da listagem.
#
# O sistema exibe os eventos seguintes.
#
# O ator verifica que o primeiro evento da segunda pagina e mais antigo que
# o ultimo evento da primeira pagina.
#
# Retorno: encerra o cenario.


# [RN1] - ORDEM POR DATA E HORA DE OCORRENCIA
# ---------------------------------------------------------------

# Os eventos sao exibidos do mais recente para o mais antigo, pela data e
# hora de ocorrencia. Nao ha outra ordenacao neste incremento (o "por
# padrao" do backlog foi retirado). [D12]

# [RN2] - HORARIO DESEMPATA O DIA
# ---------------------------------------------------------------

# Eventos do mesmo dia sao ordenados pela hora de ocorrencia.


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Ordem E8, E7, E6, E5, E4, E3, E2, E1 (decrescente pela ocorrencia).
# A1:
# - Ordem E6, E5, E4, E3, E2 mantida com o filtro.
# A2:
# - A ordem continua entre paginas.
#
# Duvidas relacionadas: D12, D18 (ver docs/DUVIDAS.md)
