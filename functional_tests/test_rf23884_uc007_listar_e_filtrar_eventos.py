'''
UC007 - Listar e filtrar eventos dos inversores

Objetivo: Verificar que o usuario visualiza a listagem de eventos com os
campos definidos e que os filtros por periodo, nivel de severidade, inversor
e usina, isolados ou combinados, exibem somente os eventos que atendem a
todos os filtros aplicados.

Requisito:
- RF23884 - Listagem e filtros de eventos
  (Epic 23766 - Acompanhamento de Eventos Gerados nos Inversores)
  Trecho: "...listar os eventos gerados nos inversores... com as informacoes:
  ID do inversor, Usina, Data e hora de ocorrencia, Tipo, Descricao e Nivel
  de severidade (Informacao, Alerta ou Critico)... A listagem pode ser
  filtrada por periodo (data de inicio e data de fim), nivel de severidade,
  inversor e usina, e exibe somente os eventos que atendem a todos os
  filtros aplicados."

Atores:
- Gestor (os demais perfis e o escopo de usinas estao no UC010)

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - O usuario "gestor.teste", com perfil Gestor e acesso as usinas "Usina A"
#   e "Usina B", esta autenticado.
# - A Usina A tem os inversores INV-A1 e INV-A2; a Usina B tem o inversor
#   INV-B1.
# - Os oito eventos da tabela de dados estao registrados no sistema.
# - Nenhum filtro esta aplicado ao abrir a listagem.
# - Os niveis de severidade Informacao, Alerta e Critico existem no registro
#   do evento. [D11]


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Eventos registrados (tipos e descricoes sao exemplos):
#
#   Ev | Inversor | Usina   | Data e hora ocorrencia | Tipo                | Severidade
#   ---|----------|---------|------------------------|---------------------|-----------
#   E1 | INV-A1   | Usina A | 05/10/2026 09:00       | Reinicializacao     | Informacao
#   E2 | INV-A1   | Usina A | 08/10/2026 14:30       | Sobretensao         | Alerta
#   E3 | INV-A2   | Usina A | 10/10/2026 11:15       | Sobretensao         | Alerta
#   E4 | INV-A1   | Usina A | 12/10/2026 08:00       | Falha de comunicacao| Critico
#   E5 | INV-B1   | Usina B | 12/10/2026 16:45       | Sobretensao         | Alerta
#   E6 | INV-A1   | Usina A | 15/10/2026 17:30       | Sobretensao         | Alerta
#   E7 | INV-A1   | Usina A | 20/10/2026 09:15       | Falha de comunicacao| Critico
#   E8 | INV-B1   | Usina B | 25/10/2026 10:00       | Reinicializacao     | Informacao
#
# Cada evento tambem tem uma descricao (ex.: E2 = "Tensao acima do limite").
#
# Filtros do FP: data de inicio 01/10/2026, data de fim 18/10/2026, nivel de
# severidade Alerta, usina "Usina A", inversor INV-A1.
# Resultado esperado do FP: E6 e E2, nessa ordem.
#
# Os nomes dos campos e do botao ("Data de inicio", "Data de fim", "Nivel de
# severidade", "Usina", "Inversor", "Buscar") sao os usados neste roteiro.


# [FP] - FLUXO PRINCIPAL (todos os filtros combinados)
# ---------------------------------------------------------------

# O ator acessa a pagina de listagem de eventos.
#
# O sistema exibe a listagem com os eventos e os campos de filtro: Data de
# inicio, Data de fim, Nivel de severidade, Inversor e Usina.
#
# O ator verifica que cada linha da listagem mostra o ID do inversor, a
# usina, a data e hora de ocorrencia, o tipo, a descricao e o nivel de
# severidade. [RN1]
#
# O ator informa "01/10/2026" no campo Data de inicio.
#
# O ator informa "18/10/2026" no campo Data de fim.
#
# O ator seleciona "Alerta" no campo Nivel de severidade.
#
# O ator seleciona "Usina A" no campo Usina.
#
# O ator seleciona "INV-A1" no campo Inversor.
#
# O ator clica no botao "Buscar".
#
# O sistema valida os filtros informados (periodo com data de inicio igual
# ou anterior a data de fim). [RN2] [UC011]
#
# O sistema exibe a lista com somente os eventos que atendem a TODOS os
# filtros aplicados. [RN2]
#
# O ator verifica que a lista tem dois eventos, E6 (15/10/2026 17:30) e E2
# (08/10/2026 14:30), e que cada um esta no periodo, e da Usina A, e do
# inversor INV-A1 e tem severidade Alerta.
#
# O ator verifica que E1, E3, E4, E5, E7 e E8 nao aparecem.


# [A1] - FILTRAR SOMENTE POR PERIODO
# ---------------------------------------------------------------
# Desvio: o ator informa apenas as datas, antes de clicar em "Buscar".

# O ator informa Data de inicio "01/10/2026" e Data de fim "09/10/2026", deixa
# os demais campos sem preencher e clica em "Buscar".
#
# O sistema valida o periodo e exibe os eventos do periodo, de qualquer
# usina, inversor e severidade. [RN2] [RN3]
#
# O ator verifica que a lista tem E2 e E1, nessa ordem, e nenhum outro.
#
# Retorno: encerra o cenario.


# [A2] - FILTRAR SOMENTE POR USINA
# ---------------------------------------------------------------
# Desvio: o ator seleciona apenas a usina.

# O ator seleciona "Usina B" no campo Usina e clica em "Buscar".
#
# O sistema exibe somente eventos da Usina B. [RN2]
#
# O ator verifica que a lista tem E8 e E5, nessa ordem.
#
# Retorno: encerra o cenario.


# [A3] - FILTRAR SOMENTE POR INVERSOR
# ---------------------------------------------------------------
# Desvio: o ator seleciona apenas o inversor.

# O ator seleciona "INV-A2" no campo Inversor e clica em "Buscar".
#
# O sistema exibe somente eventos desse inversor. [RN2]
#
# O ator verifica que a lista tem apenas E3.
#
# Retorno: encerra o cenario.


# [A4] - FILTRAR SOMENTE POR NIVEL DE SEVERIDADE
# ---------------------------------------------------------------
# Desvio: o ator seleciona apenas a severidade.

# O ator abre o campo Nivel de severidade e verifica que ele oferece
# Informacao, Alerta e Critico. [D11]
#
# O ator seleciona "Critico" e clica em "Buscar".
#
# O sistema exibe somente eventos de severidade Critico. [RN2]
#
# O ator verifica que a lista tem E7 e E4, nessa ordem.
#
# Retorno: encerra o cenario.


# [A5] - USAR DOIS FILTROS
# ---------------------------------------------------------------
# Desvio: o ator combina so dois campos.

# O ator seleciona "Usina A" no campo Usina e "Alerta" no campo Nivel de
# severidade e clica em "Buscar".
#
# O sistema exibe somente eventos da Usina A com severidade Alerta. [RN2]
#
# O ator verifica que a lista tem E6, E3 e E2, nessa ordem, e que o evento
# E5 (Alerta, mas da Usina B) nao aparece.
#
# Retorno: encerra o cenario.


# [A6] - BUSCAR SEM FILTROS
# ---------------------------------------------------------------
# Desvio: o ator clica em "Buscar" sem preencher nenhum campo.

# O ator clica em "Buscar" sem informar nenhum filtro.
#
# O sistema exibe todos os eventos das usinas a que o ator tem acesso (E1 a
# E8 para o Gestor da massa de teste), do mais recente para o mais antigo.
# [RN3] [D14]
#
# O ator verifica que as oito linhas aparecem (distribuidas em paginas, se
# houver paginacao: UC012).
#
# Retorno: encerra o cenario.


# [A7] - ALTERAR FILTROS DEPOIS DE UMA BUSCA
# ---------------------------------------------------------------
# Desvio: apos o FP, o ator muda um filtro.

# O ator troca o campo Nivel de severidade de "Alerta" para "Critico", mantem
# os demais filtros e clica em "Buscar".
#
# O sistema exibe somente os eventos que atendem aos novos filtros: E7 nao
# aparece (a data de ocorrencia 20/10/2026 esta fora de 01/10 a 18/10) e E4
# aparece.
#
# O ator verifica que a lista tem apenas E4.
#
# Retorno: encerra o cenario.


# [RN1] - CAMPOS DA LISTAGEM
# ---------------------------------------------------------------

# Cada evento mostra: ID do inversor, Usina, Data e hora de ocorrencia,
# Tipo, Descricao e Nivel de severidade (Informacao, Alerta ou Critico).
# [D11]

# [RN2] - FILTROS COMBINADOS
# ---------------------------------------------------------------

# A listagem pode ser filtrada por periodo (data de inicio e data de fim),
# nivel de severidade, inversor e usina, e exibe somente os eventos que
# atendem a todos os filtros aplicados (combinacao E, nao OU).

# [RN3] - FILTROS OPCIONAIS
# ---------------------------------------------------------------

# Os filtros sao opcionais e combinaveis. Sem nenhum filtro, a listagem exibe
# todos os eventos das usinas a que o usuario tem acesso. [D14]


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Lista com E6 e E2 apenas, nessa ordem, com os seis campos preenchidos.
# A1: E2 e E1. A2: E8 e E5. A3: E3. A4: E7 e E4. A5: E6, E3 e E2.
# A6: os oito eventos. A7: somente E4.
#
# Duvidas relacionadas: D11, D14 (ver docs/DUVIDAS.md)
