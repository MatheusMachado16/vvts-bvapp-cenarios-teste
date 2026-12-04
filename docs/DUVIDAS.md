# Duvidas

Pontos que os requisitos deixavam em aberto e a decisao adotada nos cenarios. As decisoes sao proposta da equipe e ainda nao foram confirmadas pelos stakeholders.

| ID | Cenarios | Duvida | Decisao adotada |
|----|----------|--------|-----------------|
| D01 | UC001 | O filtro "(periodo)" obrigatorio e, na verdade, a usina? | A obrigatoria e a selecao da usina, com mais de uma usina |
| D02 | UC001 | O que acontece com uma unica usina? | O grafico e exibido direto |
| D03 | UC001 | Qual ano aparece ao abrir e quais anos o seletor oferece? | Ano corrente; anos desde o primeiro com dados |
| D04 | UC001 | Como indicar meses sem dados? | Sem barra e com o texto "Sem dados" |
| D05 | UC001 | Linha ou indicador? O que e "esperado"? | Linha identificada com a media mensal; abaixo da linha = abaixo da media |
| D06 | UC001 | Meses sem dados entram na media? | Ficam fora. Sem dados em nenhum mes, a linha nao e exibida |
| D07 | UC001 | O que ocorre se a exportacao falhar? | Mensagem "Nao foi possivel exportar o grafico. Tente novamente." e nenhum arquivo |
| D08 | UC001 | Conteudo e nome do arquivo exportado? | Grafico com titulo, ano e usina; nome "geracao_<usina>_<ano>". Em aberto: usina com espaco ou acento e extensao .jpg ou .jpeg |
| D09 | UC001 | "Administrador" e diferente de "Gestor"? | So o Gestor acessa |
| D10 | UC001, UC002 | Como o acesso e negado? | Menu oculto e mensagem "Voce nao tem permissao para acessar esta tela." |
| D11 | UC002 | Quais sao os niveis de severidade? | Informacao, Alerta e Critico (incluir no registro do evento, 24842) |
| D12 | UC002 | Ordem pelo timestamp de ocorrencia ou de registro? | Ocorrencia, do mais recente ao mais antigo |
| D13 | UC002 | Qual o texto da mensagem sem resultado? | "Nenhum evento encontrado para os filtros aplicados." |
| D14 | UC002 | Os filtros sao opcionais? E as datas inconsistentes? | Opcionais e combinaveis. Inicio posterior ao fim: mensagem "A data de inicio nao pode ser posterior a data de fim." e filtro nao aplicado. Uma so data: "a partir de" ou "ate" |
| D15 | UC002 | Cada perfil ve eventos de todas as usinas? | So das usinas a que tem acesso |
| D16 | UC001 | Mes com coleta de 0 kWh e "sem dados"? Entra na media? | Sem decisao |
| D17 | UC002 | Qual o tamanho da pagina? | Sem decisao |
| D18 | UC002 | O dia da data de fim entra por inteiro? | Sim, ate 23:59:59 |

D19 - UC002, A4: o cenario diz que, com periodo invertido, a listagem mantem os
eventos de antes do clique (E8 a E1), mas o passo anterior deixa apenas E6.
Decisao: o teste reabre a listagem antes desse passo; com periodo invertido o
sistema exibe a mensagem e ignora as datas.

D17 (decisao de implementacao): a listagem usa 10 eventos por pagina, na
constante EVENTOS_POR_PAGINA. O controle so aparece com mais de uma pagina.
