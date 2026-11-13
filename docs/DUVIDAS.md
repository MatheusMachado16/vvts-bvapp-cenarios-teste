# Duvidas

Pontos que os requisitos deixavam em aberto e a decisao adotada nos cenarios. As decisoes sao proposta da equipe e ainda nao foram confirmadas pelos stakeholders.

| ID | Cenarios | Duvida | Decisao adotada |
|----|----------|--------|-----------------|
| D01 | UC002 | O filtro "(periodo)" obrigatorio e, na verdade, a usina? | A obrigatoria e a selecao da usina, com mais de uma usina |
| D02 | UC001, UC002 | O que acontece com uma unica usina? | O grafico e exibido direto |
| D03 | UC001, UC003 | Qual ano aparece ao abrir e quais anos o seletor oferece? | Ano corrente; anos desde o primeiro com dados |
| D04 | UC003 | Como indicar meses sem dados? | Sem barra e com o texto "Sem dados" |
| D05 | UC004 | Linha ou indicador? O que e "esperado"? | Linha identificada com a media mensal; abaixo da linha = abaixo da media |
| D06 | UC004 | Meses sem dados entram na media? | Ficam fora. Sem dados em nenhum mes, a linha nao e exibida |
| D07 | UC005 | O que ocorre se a exportacao falhar? | Mensagem "Nao foi possivel exportar o grafico. Tente novamente." e nenhum arquivo |
| D08 | UC005 | Conteudo e nome do arquivo exportado? | Grafico com titulo, ano e usina; nome "geracao_<usina>_<ano>". Em aberto: usina com espaco ou acento e extensao .jpg ou .jpeg |
| D09 | UC006 | "Administrador" e diferente de "Gestor"? | So o Gestor acessa |
| D10 | UC006, UC010 | Como o acesso e negado? | Menu oculto e mensagem "Voce nao tem permissao para acessar esta tela." |
| D11 | UC007 | Quais sao os niveis de severidade? | Informacao, Alerta e Critico (incluir no registro do evento, 24842) |
| D12 | UC008 | Ordem pelo timestamp de ocorrencia ou de registro? | Ocorrencia, do mais recente ao mais antigo |
| D13 | UC009 | Qual o texto da mensagem sem resultado? | "Nenhum evento encontrado para os filtros aplicados." |
| D14 | UC007, UC011 | Os filtros sao opcionais? E as datas inconsistentes? | Opcionais e combinaveis. Inicio posterior ao fim: mensagem "A data de inicio nao pode ser posterior a data de fim." e filtro nao aplicado. Uma so data: "a partir de" ou "ate" |
| D15 | UC010 | Cada perfil ve eventos de todas as usinas? | So das usinas a que tem acesso |
| D16 | UC003 | Mes com coleta de 0 kWh e "sem dados"? Entra na media? | Sem decisao |
| D17 | UC012 | Qual o tamanho da pagina? | Sem decisao |
| D18 | UC008, UC011 | O dia da data de fim entra por inteiro? | Sim, ate 23:59:59 |