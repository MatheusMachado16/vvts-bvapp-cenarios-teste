'''
UC010 - Controlar o acesso a listagem de eventos por perfil

Objetivo: Verificar que os perfis Gestor, Tecnico de Manutencao e Operador de
Usina acessam a listagem de eventos vendo apenas os eventos das usinas a que
tem acesso, e que os demais perfis nao acessam.

Requisito:
- RF23884 - Listagem e filtros de eventos
  (Epic 23766 - Acompanhamento de Eventos Gerados nos Inversores)
  Trecho: "Como Gestor, Tecnico de Manutencao ou Operador de Usina,
  gostaria de listar os eventos gerados nos inversores das usinas as quais
  tenho acesso..."
  Regra complementar (nos cenarios, decisao D10): para os demais perfis, o
  item de menu nao e exibido e o acesso direto pelo endereco exibe a
  mensagem "Voce nao tem permissao para acessar esta tela."

Atores:
- Gestor
- Tecnico de Manutencao
- Operador de Usina
- Tesoureiro (perfil sem acesso)

Autor: Matheus Yan Machado Santos
'''

# [PRE] - PRE-CONDICOES
# ---------------------------------------------------------------

# - Existe um usuario de cada perfil: Gestor, Tecnico de Manutencao, Operador
#   de Usina e Tesoureiro.
# - Os oito eventos da tabela do UC007 estao registrados.
# - Nenhum usuario esta autenticado no inicio do cenario.
# - O endereco da pagina de listagem de eventos e conhecido da equipe de
#   teste (e o mesmo para todos os perfis).


# [DADOS] - DADOS DE TESTE
# ---------------------------------------------------------------

# Usuarios, acesso a usinas e resultado esperado:
#
#   Usuario          | Perfil                | Usinas          | Eventos vistos
#   -----------------|-----------------------|-----------------|---------------
#   gestor.teste     | Gestor                | Usina A, Usina B| E1 a E8
#   tecnico.teste    | Tecnico de Manutencao | Usina A         | E1, E2, E3, E4, E6, E7
#   operador.teste   | Operador de Usina     | Usina B         | E5, E8
#   tesoureiro.teste | Tesoureiro            | (nao se aplica) | nenhum (acesso negado)
#
# Mensagem esperada no acesso negado: "Voce nao tem permissao para acessar
# esta tela."


# [FP] - FLUXO PRINCIPAL (perfil Gestor)
# ---------------------------------------------------------------

# O ator autentica-se como "gestor.teste" (perfil Gestor).
#
# O sistema exibe o menu principal.
#
# O ator verifica que o item de menu da listagem de eventos esta exibido.
# [RN1]
#
# O ator clica no item de menu.
#
# O sistema exibe a listagem de eventos.
#
# O ator verifica que aparecem os eventos E1 a E8, das Usinas A e B, as duas
# usinas a que o Gestor tem acesso. [RN2]
#
# O ator abre o campo de filtro Usina e verifica que ele oferece Usina A e
# Usina B. [RN2]


# [A1] - TECNICO DE MANUTENCAO
# ---------------------------------------------------------------
# Desvio: o ator autentica-se com outro perfil no primeiro passo.

# O ator autentica-se como "tecnico.teste" (perfil Tecnico de Manutencao) e
# acessa a listagem de eventos pelo menu.
#
# O sistema exibe a listagem de eventos. [RN1]
#
# O ator verifica que aparecem somente E1, E2, E3, E4, E6 e E7 (Usina A) e
# que E5 e E8 (Usina B) nao aparecem. [RN2] [D15]
#
# O ator abre o campo de filtro Usina e verifica que ele oferece somente
# Usina A.
#
# Retorno: encerra o cenario.


# [A2] - OPERADOR DE USINA
# ---------------------------------------------------------------
# Desvio: igual ao A1, com o usuario "operador.teste".

# O ator autentica-se como "operador.teste" (perfil Operador de Usina) e
# acessa a listagem de eventos pelo menu.
#
# O sistema exibe a listagem de eventos. [RN1]
#
# O ator verifica que aparecem somente E5 e E8 (Usina B) e que os eventos da
# Usina A nao aparecem. [RN2] [D15]
#
# O ator verifica que o campo de filtro Usina oferece somente Usina B.
#
# Retorno: encerra o cenario.


# [A3] - PERFIL SEM PERMISSAO
# ---------------------------------------------------------------
# Desvio: o ator autentica-se com um perfil que nao esta no requisito.

# O ator autentica-se como "tesoureiro.teste" (perfil Tesoureiro).
#
# O sistema exibe o menu principal.
#
# O ator verifica que o item de menu da listagem de eventos NAO e exibido.
# [RN3]
#
# O ator digita diretamente, no navegador, o endereco da listagem de
# eventos.
#
# O sistema nao exibe a listagem e exibe a mensagem "Voce nao tem permissao
# para acessar esta tela." [RN3] [D10]
#
# O ator verifica que nenhum evento foi mostrado.
#
# Retorno: encerra o cenario.


# [A4] - FILTRAR POR USINA DENTRO DO ESCOPO
# ---------------------------------------------------------------
# Desvio: o Gestor usa o filtro de usina.

# O ator "gestor.teste" seleciona "Usina B" no campo Usina e clica em
# "Buscar".
#
# O sistema exibe somente E8 e E5.
#
# O ator verifica que o filtro nao mostra eventos de usinas fora do acesso
# do Gestor.
#
# Retorno: encerra o cenario.


# [RN1] - PERFIS COM ACESSO
# ---------------------------------------------------------------

# Os perfis Gestor, Tecnico de Manutencao e Operador de Usina veem o item de
# menu e acessam a listagem de eventos.

# [RN2] - ESCOPO POR USINA
# ---------------------------------------------------------------

# Cada perfil visualiza apenas os eventos das usinas a que tem acesso, e o
# filtro de usina oferece somente essas usinas. [D15]

# [RN3] - PERFIS SEM ACESSO
# ---------------------------------------------------------------

# Os perfis nao citados no requisito nao tem acesso: o item de menu nao e
# exibido e o acesso direto pelo endereco mostra a mensagem "Voce nao tem
# permissao para acessar esta tela." [D10]


# RESULTADO ESPERADO
# ---------------------------------------------------------------

# FP:
# - Gestor: menu exibido, eventos E1 a E8, filtro com as duas usinas.
# A1:
# - Tecnico: so eventos da Usina A (E1, E2, E3, E4, E6, E7).
# A2:
# - Operador: so eventos da Usina B (E5, E8).
# A3:
# - Tesoureiro: menu oculto, acesso direto negado com a mensagem.
# A4:
# - Filtro por usina dentro do escopo do Gestor.
#
# Duvidas relacionadas: D10, D15 (ver docs/DUVIDAS.md)
