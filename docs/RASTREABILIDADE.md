# Rastreabilidade

Onde cada regra dos requisitos e verificada nos cenarios.

## RF29677 - Visualizacao e exportacao grafica de geracao por periodo

| Regra | Cenarios |
|-------|----------|
| Grafico de barras com o total mensal (kWh), de janeiro a dezembro | UC001 |
| Ano padrao, seletor de anos e troca de ano sem recarregar | UC001, UC002 |
| Usina obrigatoria com mais de uma usina | UC002 |
| Tooltip com valor em kWh e mes/ano | UC001, UC003 |
| Meses sem dados: sem barra e com "Sem dados" | UC003 |
| Linha de referencia com a media mensal | UC004 |
| Exportacao em JPEG ou PDF | UC005 |
| Falha na exportacao | UC005 |
| Acesso somente do Gestor | UC006 |

## RF23884 - Listagem e filtros de eventos 

| Regra | Cenarios |
|-------|----------|
| Campos exibidos na listagem | UC007 |
| Filtros por periodo, severidade, inversor e usina | UC007 |
| Filtros opcionais e periodo (datas inconsistentes) | UC007, UC011 |
| Ordem do mais recente ao mais antigo | UC008 |
| Mensagem quando nenhum evento e encontrado | UC009 |
| Acesso por perfil e escopo de usinas | UC010 |
| Paginacao | UC012 |

## RF29689 - Visualizacao e exportacao grafica de injecao por periodo

Requisito revisado, sem cenarios nesta entrega.