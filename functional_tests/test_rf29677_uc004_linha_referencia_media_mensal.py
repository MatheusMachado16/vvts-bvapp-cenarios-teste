'''
UC004 - Exibir linha de referencia com a media mensal de geracao

Objetivo: Verificar que o grafico exibe uma linha de referencia identificada
com o valor da media mensal de geracao do ano selecionado, calculada apenas
com os meses que tem dados, e que a linha acompanha o ano escolhido.

Requisito:
- RF29677 - Visualizacao e exportacao grafica de geracao por periodo
  (Epic 23761 - Obtencao dos Valores Gerados nos Inversores)
  Trecho: "...com uma linha de referencia da media mensal desse ano... Meses
  sem dados coletados... nao entram no calculo da media."

Atores:
- Gestor

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - O ano corrente do sistema e 2026.
# - O usuario "gestor.teste", com perfil Gestor e acesso somente a "Usina A",
#   esta autenticado.
# - A Usina A tem dados coletados em todos os meses de 2025.
# - A Usina A tem dados coletados de janeiro a junho de 2026 e nenhum dado
#   de julho a dezembro de 2026.
# - A Usina A nao tem nenhum dado coletado em um terceiro ano de teste
#   ("ano vazio", usado no A2).


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Energia gerada pela Usina A, em kWh, e media esperada:
#
#   Mes | 2025     | 2026
#   ----|----------|---------
#   Jan | 1.000,00 | 1.100,00
#   Fev | 1.200,00 | 1.300,00
#   Mar |   600,00 |   900,00
#   Abr | 1.400,00 | 1.500,00
#   Mai | 1.300,00 | 1.500,00
#   Jun | 1.500,00 | 1.500,00
#   Jul | 1.100,00 | sem dados
#   Ago | 1.300,00 | sem dados
#   Set | 1.200,00 | sem dados
#   Out | 1.400,00 | sem dados
#   Nov | 1.300,00 | sem dados
#   Dez | 1.100,00 | sem dados
#
#   Total          | 14.400,00 (12 meses) | 7.800,00 (6 meses com dados)
#   Media esperada |  1.200,00 kWh        | 1.300,00 kWh  (7.800 / 6)
#
# Se os meses sem dados entrassem como zero, a media de 2026 seria 650,00
# kWh (7.800 / 12). O valor correto, pelo requisito, e 1.300,00 kWh.


# [FP] - FLUXO PRINCIPAL (ano com todos os meses preenchidos)
# ---------------------------------------------------------------

# O ator acessa a tela de visualizacao grafica de geracao por periodo e
# escolhe o ano 2025 no seletor de ano.
#
# O sistema exibe o grafico de barras de 2025 com uma linha de referencia
# horizontal. [RN1]
#
# O ator verifica que a linha esta identificada com o valor da media mensal
# (ex.: "Media: 1.200,00 kWh"). [RN1]
#
# O ator verifica que a linha esta posicionada no valor 1.200,00 kWh, de
# acordo com a escala do eixo vertical. [RN2]
#
# O ator compara cada barra com a linha e verifica que as barras abaixo dela
# sao as de janeiro (1.000,00), marco (600,00), julho (1.100,00) e dezembro
# (1.100,00), as quatro abaixo da media. [RN3]
#
# O ator verifica que as barras de fevereiro e setembro (1.200,00) tocam a
# linha, sem estar acima nem abaixo, e que as demais seis estao acima.


# [A1] - ANO COM MESES SEM DADOS
# ---------------------------------------------------------------
# Desvio: o ator escolhe 2026 em vez de 2025.

# O ator escolhe o ano 2026 no seletor de ano.
#
# O sistema atualiza o grafico e a linha de referencia. [RN1]
#
# O ator verifica que a linha passou a mostrar "Media: 1.300,00 kWh" e esta
# posicionada em 1.300,00, e nao em 650,00. [RN2]
#
# O ator verifica que a media considerou somente janeiro a junho: os meses
# de julho a dezembro (sem barra) nao puxaram a linha para baixo. [RN2] [D06]
#
# O ator verifica que as barras de janeiro (1.100,00) e marco (900,00) estao
# abaixo da linha, que fevereiro (1.300,00) toca a linha e que abril, maio e
# junho (1.500,00) estao acima.
#
# Retorno: o ator volta a escolher 2025 e verifica que a linha volta a
# 1.200,00 kWh. Encerra o cenario.


# [A2] - ANO SEM NENHUM DADO
# ---------------------------------------------------------------
# Desvio: o ator escolhe o ano vazio.

# O ator escolhe o ano em que nenhum mes tem dados.
#
# O sistema exibe os 12 meses sem barra e com "Sem dados" (UC003).
#
# O ator verifica que a linha de referencia NAO e exibida e que nenhuma
# mensagem de erro aparece. [RN4] [D06]
#
# Retorno: encerra o cenario.


# [A3] - CONFERIR A LINHA APOS EXPORTAR
# ---------------------------------------------------------------
# Desvio: o ator exporta o grafico com a linha exibida.

# O ator exporta o grafico de 2025 (JPEG ou PDF), conforme o UC005.
#
# O ator abre o arquivo e verifica que a linha de referencia e a sua
# identificacao (1.200,00 kWh) aparecem no grafico exportado.
#
# Retorno: encerra o cenario.


# [RN1] - LINHA DE REFERENCIA IDENTIFICADA
# ---------------------------------------------------------------

# O grafico exibe uma linha de referencia identificada com o valor da media
# mensal de geracao (kWh) do ano selecionado. A linha acompanha o ano e a
# usina selecionados. [D05]

# [RN2] - CALCULO DA MEDIA
# ---------------------------------------------------------------

# Media mensal = soma da energia dos meses com dados / numero de meses com
# dados. Meses sem dados coletados nao entram no calculo. [D06]

# [RN3] - MESES ABAIXO DA MEDIA
# ---------------------------------------------------------------

# Os meses cuja barra esta abaixo da linha estao abaixo da media. (O termo
# "abaixo do esperado" do backlog foi substituido por "abaixo da media".) [D05]

# [RN4] - SEM DADOS EM NENHUM MES
# ---------------------------------------------------------------

# Se nenhum mes do ano selecionado tem dados, a linha de referencia nao e
# exibida. [D06]


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Linha identificada em 1.200,00 kWh (2025); quatro barras abaixo, duas
#   sobre a linha e seis acima.
# A1:
# - Linha em 1.300,00 kWh (2026), calculada so com jan a jun.
# A2:
# - Ano sem dados: sem linha e sem erro.
# A3:
# - A linha aparece tambem no arquivo exportado.
#
# Duvidas relacionadas: D05, D06 (ver docs/DUVIDAS.md)
