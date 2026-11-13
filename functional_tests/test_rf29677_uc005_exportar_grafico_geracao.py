'''
UC005 - Exportar grafico de geracao (JPEG ou PDF)

Objetivo: Verificar que o Gestor exporta o grafico de geracao exibido como
imagem JPEG ou como arquivo PDF, com o conteudo e o nome definidos, e que a
falha na exportacao e informada sem gerar arquivo.

Requisito:
- RF29677 - Visualizacao e exportacao grafica de geracao por periodo
  (Epic 23761 - Obtencao dos Valores Gerados nos Inversores)
  Trecho: "...e exporta-lo em JPEG ou PDF."
  Regras complementares (nos cenarios, decisoes D07/D08): o arquivo contem o
  grafico com titulo, ano e usina selecionados e e nomeado
  "geracao_<usina>_<ano>"; se a exportacao falhar, o sistema exibe a mensagem
  "Nao foi possivel exportar o grafico. Tente novamente." e nenhum arquivo e
  gerado.

Atores:
- Gestor

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - O ano corrente do sistema e 2026.
# - O usuario "gestor.teste", com perfil Gestor e acesso somente a usina
#   "Matureia", esta autenticado.
# - A usina Matureia tem dados coletados em todos os meses de 2025 e 2026.
# - O grafico de geracao de 2026 da usina Matureia ja esta exibido na tela.
# - A pasta de downloads do navegador esta vazia no inicio do cenario.


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Usina: Matureia (nome sem espacos, para o nome do arquivo)
# Ano exibido: 2026
# Formatos testados: JPEG e PDF
# Nomes esperados: "geracao_Matureia_2026.jpg" e "geracao_Matureia_2026.pdf"
#   (a extensao do JPEG, .jpg ou .jpeg, nao esta definida; vale a do formato)
# Conteudo esperado do arquivo: o grafico exibido, o titulo, o ano (2026) e a
#   usina (Matureia).
# Mensagem esperada na falha: "Nao foi possivel exportar o grafico. Tente
#   novamente."


# [FP] - FLUXO PRINCIPAL (exportar como JPEG)
# ---------------------------------------------------------------

# O ator, com o grafico de 2026 exibido, aciona a opcao de exportar o
# grafico.
#
# O sistema oferece os formatos de exportacao: imagem (JPEG) e PDF. [RN1]
#
# O ator escolhe o formato JPEG.
#
# O sistema gera o arquivo de imagem JPEG e o disponibiliza para download.
# [RN2]
#
# O ator verifica que o arquivo baixado se chama "geracao_Matureia_2026" com
# a extensao do formato JPEG. [RN3]
#
# O ator abre o arquivo e verifica que ele mostra o grafico exibido na tela
# (12 barras de 2026), o titulo, o ano 2026 e a usina Matureia. [RN2] [D08]


# [A1] - EXPORTAR COMO PDF
# ---------------------------------------------------------------
# Desvio: no passo em que o ator escolhe o formato.

# O ator escolhe o formato PDF.
#
# O sistema gera o arquivo PDF e o disponibiliza para download. [RN2]
#
# O ator verifica que o arquivo se chama "geracao_Matureia_2026.pdf". [RN3]
#
# O ator abre o PDF e verifica que ele mostra o mesmo grafico, titulo, ano e
# usina do FP. [D08]
#
# Retorno: encerra o cenario.


# [A2] - EXPORTAR APOS TROCAR ANO E USINA
# ---------------------------------------------------------------
# Desvio: o ator troca o ano antes de exportar.

# O ator escolhe o ano 2025 no seletor de ano e aguarda o grafico atualizar.
#
# O ator aciona a exportacao e escolhe o formato PDF.
#
# O sistema gera o arquivo com o grafico de 2025.
#
# O ator verifica que o nome do arquivo e "geracao_Matureia_2025.pdf" e que
# o conteudo mostra o ano 2025, e nao 2026. [RN2] [RN3]
#
# Retorno: encerra o cenario.


# [A3] - FALHA NA EXPORTACAO
# ---------------------------------------------------------------
# Desvio: a geracao do arquivo falha no passo em que o sistema gera o
# arquivo.

# Antes de escolher o formato, o ator (ou a equipe de teste) provoca a falha
# da geracao do arquivo (ex.: interrompe o servico responsavel pela
# exportacao).
#
# O ator aciona a exportacao e escolhe o formato JPEG.
#
# O sistema exibe a mensagem "Nao foi possivel exportar o grafico. Tente
# novamente." [RN4] [D07]
#
# O ator verifica que nenhum arquivo foi baixado (a pasta de downloads
# continua vazia) e que o grafico continua exibido na tela.
#
# Retorno: o servico e restabelecido, o ator tenta de novo e obtem o arquivo
# do FP. Encerra o cenario.


# [RN1] - FORMATOS DE EXPORTACAO
# ---------------------------------------------------------------

# O Gestor pode exportar o grafico exibido como imagem (JPEG) ou como
# arquivo PDF.

# [RN2] - CONTEUDO DO ARQUIVO
# ---------------------------------------------------------------

# O arquivo contem o grafico exibido, com titulo, ano e usina selecionados.
# [D08]

# [RN3] - NOME DO ARQUIVO
# ---------------------------------------------------------------

# O arquivo e nomeado "geracao_<usina>_<ano>", com a extensao do formato.
# Como ficam usinas com espaco ou acento no nome nao esta definido. [D08]

# [RN4] - FALHA NA EXPORTACAO
# ---------------------------------------------------------------

# Se a exportacao falhar, o sistema exibe a mensagem "Nao foi possivel
# exportar o grafico. Tente novamente." e nenhum arquivo e gerado. [D07]


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Arquivo JPEG "geracao_Matureia_2026" com grafico, titulo, ano e usina.
# A1:
# - Arquivo "geracao_Matureia_2026.pdf" com o mesmo conteudo.
# A2:
# - Arquivo "geracao_Matureia_2025.pdf" com os dados de 2025.
# A3:
# - Mensagem de erro exibida e nenhum arquivo gerado.
#
# Duvidas relacionadas: D07, D08 (ver docs/DUVIDAS.md)
