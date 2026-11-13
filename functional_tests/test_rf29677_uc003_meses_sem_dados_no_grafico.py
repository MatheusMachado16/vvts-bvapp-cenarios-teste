'''
UC003 - Exibir meses sem dados no grafico de geracao

Objetivo: Verificar que os meses sem dados coletados aparecem no grafico sem
barra e com a indicacao "Sem dados", sem gerar erro, e que o tooltip desses
meses tambem indica "Sem dados".

Requisito:
- RF29677 - Visualizacao e exportacao grafica de geracao por periodo
  (Epic 23761 - Obtencao dos Valores Gerados nos Inversores)
  Trecho: "Meses sem dados coletados devem ser exibidos sem barra e com a
  indicacao 'Sem dados'..."

Atores:
- Gestor

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - O ano corrente do sistema e 2026.
# - O usuario "gestor.teste", com perfil Gestor e acesso somente a "Usina A",
#   esta autenticado.
# - A Usina A tem dados coletados de janeiro a junho de 2026 e NENHUM dado
#   coletado de julho a dezembro de 2026.
# - A Usina A tem dados coletados em todos os meses de 2025.


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Energia gerada pela Usina A em 2026, em kWh:
#
#   Mes | kWh
#   ----|---------
#   Jan | 1.100,00
#   Fev | 1.300,00
#   Mar |   900,00
#   Abr | 1.500,00
#   Mai | 1.500,00
#   Jun | 1.500,00
#   Jul a Dez | sem dados coletados
#
# Ano sem nenhum dado coletado para o A1: um ano em que a Usina A ainda nao
# teve coleta (ex.: a tela aberta antes da primeira coleta do ano).


# [FP] - FLUXO PRINCIPAL
# ---------------------------------------------------------------

# O ator acessa a tela de visualizacao grafica de geracao por periodo, que
# abre no ano 2026.
#
# O sistema exibe o grafico da Usina A sem nenhuma mensagem de erro. [RN2]
#
# O ator verifica que janeiro a junho tem uma barra cada, com a altura
# proporcional aos valores da tabela de dados.
#
# O ator verifica que julho a dezembro aparecem SEM barra e com a indicacao
# "Sem dados" na posicao de cada mes. [RN1]
#
# O ator posiciona o cursor sobre a posicao de julho.
#
# O sistema exibe um tooltip com "Sem dados" e o mes/ano "07/2026". [RN3]
#
# O ator repete o passo anterior para dezembro e verifica o tooltip
# "Sem dados - 12/2026".
#
# O ator posiciona o cursor sobre a barra de marco e verifica que o tooltip
# continua mostrando o valor ("900,00 kWh - 03/2026"), sem a indicacao
# "Sem dados".


# [A1] - ANO SEM NENHUM DADO COLETADO
# ---------------------------------------------------------------
# Desvio: o ator escolhe, no inicio do FP, um ano em que nao ha dados em
# nenhum mes.

# O ator acessa a tela com um ano em que a Usina A nao tem nenhum dado
# coletado. (O ano so e oferecido pelo seletor se estiver entre o primeiro
# ano com dados e o ano corrente: ver [D03].)
#
# O sistema exibe o grafico com os 12 meses sem barra e com a indicacao
# "Sem dados" em cada um, sem gerar erro. [RN1] [RN2]
#
# O ator verifica que a linha de referencia da media nao e exibida (ver
# UC004).
#
# Retorno: encerra o cenario.


# [A2] - TROCAR PARA UM ANO COM TODOS OS MESES PREENCHIDOS
# ---------------------------------------------------------------
# Desvio: apos o FP, o ator troca o ano.

# O ator escolhe o ano 2025 no seletor de ano.
#
# O sistema atualiza o grafico sem recarregar a pagina.
#
# O ator verifica que as 12 barras estao presentes e que a indicacao
# "Sem dados" nao aparece em nenhum mes.
#
# Retorno: encerra o cenario.


# [A3] - MES COM VALOR COLETADO IGUAL A ZERO
# ---------------------------------------------------------------
# Desvio: caso de borda entre "sem dados" e "dado coletado igual a 0 kWh".

# O requisito nao diz como tratar um mes em que houve coleta, mas o total
# gerado foi 0 kWh (ex.: usina parada o mes inteiro). Nao se sabe se ele e
# exibido como "Sem dados" ou como barra de altura zero, nem se entra na
# media. Fluxo pendente de definicao, sem passos de verificacao. [D16]


# [RN1] - MESES SEM DADOS
# ---------------------------------------------------------------

# Meses sem dados coletados sao exibidos sem barra e com a indicacao
# "Sem dados" na posicao do mes. A diferenciacao e feita por texto, nao por
# cor ou hachura. [D04]

# [RN2] - SEM ERRO
# ---------------------------------------------------------------

# A ausencia de dados em um ou mais meses nao gera erro nem quebra o grafico.

# [RN3] - TOOLTIP DE MES SEM DADOS
# ---------------------------------------------------------------

# Ao passar o cursor sobre um mes sem dados, o tooltip exibe "Sem dados" e o
# mes/ano correspondente.


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Jan a jun com barras; jul a dez sem barra e com "Sem dados".
# - Tooltips de jul/2026 e dez/2026 mostram "Sem dados" e o mes/ano.
# - Nenhuma mensagem de erro.
# A1:
# - Os 12 meses aparecem com "Sem dados" e a linha de referencia some.
# A2:
# - Em 2025 nenhum mes mostra "Sem dados".
#
# Duvidas relacionadas: D03, D04, D16 (ver docs/DUVIDAS.md)
