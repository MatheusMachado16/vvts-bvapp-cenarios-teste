'''
UC012 - Paginar a listagem de eventos

Objetivo: Verificar que a listagem de eventos e paginada, com controle de
navegacao entre paginas, mantendo a ordem decrescente e os filtros aplicados.

Requisito:
- RF23884 - Listagem e filtros de eventos
  (Epic 23766 - Acompanhamento de Eventos Gerados nos Inversores)
  Regra complementar (nos cenarios, decisao D17): a listagem e paginada, com
  controle de navegacao, no mesmo padrao da consulta historica de medicoes
  (24994: "Os resultados sao apresentados de forma paginada, com controle de
  navegacao entre paginas").

Atores:
- Gestor

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - O usuario "gestor.teste", com perfil Gestor e acesso as usinas "Usina A"
#   e "Usina B", esta autenticado.
# - Existem mais eventos registrados do que cabem em uma unica pagina da
#   listagem. O tamanho da pagina nao esta definido no requisito. [D17]
# - Nenhum filtro esta aplicado ao abrir a listagem.


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Massa: T eventos, com T maior que o tamanho da pagina (P). Exemplo
# ilustrativo: se P = 10, usar 25 eventos (3 paginas: 10, 10 e 5). O valor
# real de P depende de [D17].
#
# Os eventos da massa tem datas e horas de ocorrencia distintas, sem empate.
#
# Filtro do A1: Usina A, que reduz o conjunto a um subconjunto que tambem
# ultrapassa uma pagina (se nao ultrapassar, ampliar a massa).


# [FP] - FLUXO PRINCIPAL
# ---------------------------------------------------------------

# O ator acessa a pagina de listagem de eventos.
#
# O sistema exibe a primeira pagina com os eventos mais recentes e o
# controle de navegacao entre paginas. [RN1]
#
# O ator verifica que a primeira pagina mostra o evento mais recente da
# massa no topo e que ha indicacao de que existem outras paginas.
#
# O ator clica no controle de proxima pagina.
#
# O sistema exibe a segunda pagina com os eventos seguintes. [RN1]
#
# O ator verifica que o primeiro evento da segunda pagina e mais antigo que
# o ultimo da primeira, e que nenhum evento se repete entre as duas paginas.
# [RN2]
#
# O ator clica no controle de pagina anterior.
#
# O sistema volta a exibir a primeira pagina, com os mesmos eventos de
# antes.


# [A1] - PAGINAR RESULTADOS FILTRADOS
# ---------------------------------------------------------------
# Desvio: o ator aplica um filtro antes de navegar.

# O ator seleciona "Usina A" no campo Usina e clica em "Buscar".
#
# O sistema exibe a primeira pagina dos eventos da Usina A, com controle de
# navegacao. [RN1] [RN3]
#
# O ator clica no controle de proxima pagina.
#
# O sistema exibe a segunda pagina, ainda somente com eventos da Usina A.
#
# O ator verifica que o filtro continua aplicado e que nenhum evento da
# Usina B aparece.
#
# Retorno: encerra o cenario.


# [A2] - IR PARA A ULTIMA PAGINA
# ---------------------------------------------------------------
# Desvio: o ator avanca ate o fim.

# O ator navega ate a ultima pagina.
#
# O sistema exibe os eventos mais antigos, ultima pagina, possivelmente com
# menos eventos que as anteriores.
#
# O ator verifica que o controle de proxima pagina nao permite avancar alem
# da ultima pagina e que o evento mais antigo da massa esta no fim da lista.
#
# Retorno: encerra o cenario.


# [A3] - RESULTADO QUE CABE EM UMA UNICA PAGINA
# ---------------------------------------------------------------
# Desvio: o filtro reduz o resultado a poucos eventos.

# O ator aplica filtros que devolvem menos eventos que o tamanho da pagina.
#
# O sistema exibe todos os eventos em uma unica pagina.
#
# O ator verifica que nao ha pagina seguinte para navegar. Como o controle
# aparece (ou nao) nesse caso nao esta definido. [D17]
#
# Retorno: encerra o cenario.


# [RN1] - LISTAGEM PAGINADA
# ---------------------------------------------------------------

# Os eventos sao exibidos de forma paginada, com controle de navegacao entre
# paginas, no mesmo padrao da consulta historica de medicoes. O tamanho da
# pagina nao esta definido. [D17]

# [RN2] - ORDEM ENTRE PAGINAS
# ---------------------------------------------------------------

# A ordem decrescente por data e hora de ocorrencia continua entre as
# paginas, sem repetir nem omitir eventos.

# [RN3] - FILTROS E PAGINACAO
# ---------------------------------------------------------------

# Os filtros aplicados valem para todas as paginas do resultado.


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Primeira pagina com os mais recentes; segunda pagina com os seguintes, em
#   ordem e sem repeticao; volta a primeira pagina sem alteracao.
# A1:
# - Paginas somente com eventos da Usina A.
# A2:
# - Ultima pagina com os mais antigos e sem avanco alem dela.
# A3:
# - Resultado curto em uma pagina (controle pendente de [D17]).
#
# Duvidas relacionadas: D17 (ver docs/DUVIDAS.md)
