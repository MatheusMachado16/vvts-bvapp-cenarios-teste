'''
UC006 - Controlar o acesso a tela do grafico de geracao por perfil

Objetivo: Verificar que somente o perfil Gestor acessa a tela de
visualizacao grafica de geracao e que, para os demais perfis, o item de menu
nao e exibido e o acesso direto pelo endereco e negado com mensagem.

Requisito:
- RF29677 - Visualizacao e exportacao grafica de geracao por periodo
  (Epic 23761 - Obtencao dos Valores Gerados nos Inversores)
  Trecho: "Como Gestor, gostaria de visualizar um grafico..."
  Regra complementar (nos cenarios, decisoes D09/D10): somente o Gestor
  acessa a funcionalidade; para os demais perfis, o item de menu nao e
  exibido e o acesso direto pelo endereco exibe a mensagem "Voce nao tem
  permissao para acessar esta tela."

Atores:
- Gestor
- Operador de Usina
- Tecnico de Manutencao
- Tesoureiro

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - Existe um usuario cadastrado para cada perfil: Gestor, Operador de
#   Usina, Tecnico de Manutencao e Tesoureiro.
# - Todos os usuarios tem acesso a pelo menos uma usina.
# - Nenhum usuario esta autenticado no inicio do cenario.
# - O endereco da tela de visualizacao grafica de geracao e conhecido da
#   equipe de teste (e o mesmo para todos os perfis).


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Usuarios e resultado esperado:
#
#   Usuario          | Perfil                | Item de menu | Acesso direto
#   -----------------|-----------------------|--------------|---------------
#   gestor.teste     | Gestor                | exibido      | tela exibida
#   operador.teste   | Operador de Usina     | oculto       | acesso negado
#   tecnico.teste    | Tecnico de Manutencao | oculto       | acesso negado
#   tesoureiro.teste | Tesoureiro            | oculto       | acesso negado
#
# Mensagem esperada no acesso negado: "Voce nao tem permissao para acessar
# esta tela."


# [FP] - FLUXO PRINCIPAL (perfil Gestor)
# ---------------------------------------------------------------

# O ator autentica-se como "gestor.teste" (perfil Gestor).
#
# O sistema exibe o menu principal.
#
# O ator verifica que o item de menu da visualizacao grafica de geracao esta
# exibido. [RN1]
#
# O ator clica no item de menu.
#
# O sistema exibe a tela de visualizacao grafica de geracao por periodo.
#
# O ator verifica que o grafico e o seletor de ano aparecem.
#
# O ator sai do sistema, digita diretamente o endereco da tela no navegador
# e autentica-se de novo como Gestor.
#
# O sistema exibe a mesma tela, sem mensagem de erro.


# [A1] - OPERADOR DE USINA
# ---------------------------------------------------------------
# Desvio: o ator autentica-se com outro perfil no primeiro passo.

# O ator autentica-se como "operador.teste" (perfil Operador de Usina).
#
# O sistema exibe o menu principal.
#
# O ator verifica que o item de menu da visualizacao grafica de geracao NAO
# e exibido. [RN2]
#
# O ator digita diretamente, no navegador, o endereco da tela de
# visualizacao grafica.
#
# O sistema nao exibe a tela nem o grafico e exibe a mensagem "Voce nao tem
# permissao para acessar esta tela." [RN3] [D10]
#
# O ator verifica que nenhum dado de geracao foi mostrado.
#
# Retorno: encerra o cenario.


# [A2] - TECNICO DE MANUTENCAO
# ---------------------------------------------------------------
# Desvio: igual ao A1, com o usuario "tecnico.teste".

# O ator repete todos os passos do A1 autenticado como "tecnico.teste"
# (perfil Tecnico de Manutencao).
#
# O sistema se comporta como no A1: item de menu oculto e, no acesso direto,
# mensagem "Voce nao tem permissao para acessar esta tela.". [RN2] [RN3]
#
# Retorno: encerra o cenario.


# [A3] - TESOUREIRO
# ---------------------------------------------------------------
# Desvio: igual ao A1, com o usuario "tesoureiro.teste".

# O ator repete todos os passos do A1 autenticado como "tesoureiro.teste"
# (perfil Tesoureiro).
#
# O sistema se comporta como no A1. [RN2] [RN3]
#
# Retorno: encerra o cenario.


# [A4] - PERFIL "ADMINISTRADOR"
# ---------------------------------------------------------------
# Desvio: o backlog (29686) cita "Gestor/Administrador".

# Pela decisao D09, "Administrador" nao e um perfil com acesso a esta tela:
# somente o perfil Gestor acessa. Se existir um usuario com perfil
# Administrador, ele deve ser tratado como os perfis dos fluxos A1 a A3. Se
# o stakeholder disser que Administrador e outro nome do Gestor, este fluxo
# deixa de existir. [D09]


# [RN1] - ACESSO DO GESTOR
# ---------------------------------------------------------------

# O perfil Gestor ve o item de menu e acessa a tela, tanto pelo menu quanto
# pelo endereco direto.

# [RN2] - ITEM DE MENU OCULTO
# ---------------------------------------------------------------

# Para os perfis diferentes de Gestor, o item de menu da tela nao e exibido.
# [D10]

# [RN3] - ACESSO DIRETO NEGADO
# ---------------------------------------------------------------

# Para os perfis diferentes de Gestor, o acesso direto pelo endereco nao
# exibe a tela e mostra a mensagem "Voce nao tem permissao para acessar esta
# tela." Perfis nao citados no requisito nao tem acesso. [D10]


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Gestor: item de menu exibido e tela acessivel pelo menu e pelo endereco.
# A1, A2 e A3:
# - Operador, Tecnico e Tesoureiro: item de menu oculto, acesso direto
#   negado com a mensagem, nenhum dado de geracao exibido.
# A4:
# - Pendente de confirmacao do perfil "Administrador".
#
# Duvidas relacionadas: D09, D10 (ver docs/DUVIDAS.md)
