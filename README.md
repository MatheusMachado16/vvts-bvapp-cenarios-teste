# Cenarios de teste - BVapp (VVTS, IFPB)

Documentacao de cenarios de teste dos requisitos funcionais do meu modulo do BVapp.

| Epic | Feature | Cenarios |
|------|---------|----------|
| 23761 - Obtencao dos Valores Gerados nos Inversores | 29677 - Visualizacao e exportacao grafica de geracao por periodo | UC001 a UC006 |
| 23766 - Acompanhamento de Eventos Gerados nos Inversores | 23884 - Listagem e filtros de eventos | UC007 a UC012 |

- **Autor:** Matheus Yan Machado Santos - machado.matheus@academico.ifpb.edu.br
- **Disciplina:** Verificacao, Validacao e Testes de Software - IFPB, Campus Joao Pessoa
- **Escopo:** apenas documentacao e organizacao dos arquivos. Nao ha implementacao do sistema, interface nem execucao de testes.

## Estrutura

```
bvapp-cenarios/
├── README.md                    # este arquivo
├── docs/
│   ├── DUVIDAS.md               # duvidas, decisoes adotadas e status
│   └── RASTREABILIDADE.md       # regras dos requisitos x cenarios
├── config/                      # reservado para a configuracao Django (etapas futuras)
└── functional_tests/
    ├── __init__.py
    ├── _modelo_cenario.py       # modelo a copiar para cada cenario
    └── test_rf<ID>_ucNNN_<nome>.py   # um cenario por arquivo
```

## Convencao de cada cenario

Cada arquivo traz, nesta ordem:

| Bloco | Conteudo |
|-------|----------|
| Cabecalho | Identificador e titulo, objetivo, requisito (feature, Epic e trecho verificado), atores e autoria |
| `[PRE]` | Pre-condicoes: estado do sistema e do ator antes de comecar. Nao ha acoes |
| `[DADOS]` | Dados de teste: valores concretos e massa de dados, com os resultados esperados calculados a partir deles |
| `[FP]` | Fluxo principal: passos alternando a acao do ator e a resposta do sistema |
| `[A1]`, `[A2]`... | Fluxos alternativos: cada um indica onde se separa do fluxo principal e como termina |
| `[RN1]`, `[RN2]`... | Regras de negocio extraidas do requisito |
| `RESULTADO ESPERADO` | O que o ator observa ao final de cada fluxo |

Referencias `[A1]`, `[RN1]` e `[D01]` ligam os passos aos fluxos, regras e duvidas. Os fluxos de filtro descrevem o preenchimento de cada campo, a validacao do sistema, o clique em "Buscar" e a lista exibida. Nenhuma das minhas features e CRUD (sao visualizacao, exportacao e consulta), entao a regra das quatro operacoes nao se aplica.

## Indice de cenarios

| ID | Titulo | Requisito | Arquivo | Alternativos |
|----|--------|-----------|---------|--------------|
| UC001 | Visualizar grafico mensal de geracao por ano | RF29677 | `test_rf29677_uc001_visualizar_grafico_geracao.py` | 2 |
| UC002 | Filtrar grafico de geracao por usina | RF29677 | `test_rf29677_uc002_filtrar_grafico_por_usina.py` | 2 |
| UC003 | Exibir meses sem dados no grafico de geracao | RF29677 | `test_rf29677_uc003_meses_sem_dados_no_grafico.py` | 3 |
| UC004 | Exibir linha de referencia com a media mensal | RF29677 | `test_rf29677_uc004_linha_referencia_media_mensal.py` | 3 |
| UC005 | Exportar grafico de geracao (JPEG ou PDF) | RF29677 | `test_rf29677_uc005_exportar_grafico_geracao.py` | 3 |
| UC006 | Controlar acesso a tela do grafico por perfil | RF29677 | `test_rf29677_uc006_acesso_grafico_geracao_por_perfil.py` | 4 |
| UC007 | Listar e filtrar eventos dos inversores | RF23884 | `test_rf23884_uc007_listar_e_filtrar_eventos.py` | 7 |
| UC008 | Exibir eventos em ordem cronologica decrescente | RF23884 | `test_rf23884_uc008_ordem_cronologica_eventos.py` | 2 |
| UC009 | Informar ausencia de eventos para os filtros | RF23884 | `test_rf23884_uc009_listagem_eventos_sem_resultado.py` | 3 |
| UC010 | Controlar acesso a listagem de eventos por perfil | RF23884 | `test_rf23884_uc010_acesso_listagem_eventos_por_perfil.py` | 4 |
| UC011 | Validar o periodo do filtro de eventos | RF23884 | `test_rf23884_uc011_validar_periodo_filtro_eventos.py` | 3 |
| UC012 | Paginar a listagem de eventos | RF23884 | `test_rf23884_uc012_paginar_listagem_eventos.py` | 3 |

Todos os cenarios tem autoria de Matheus Yan Machado Santos.
