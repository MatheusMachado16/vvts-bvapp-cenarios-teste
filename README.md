# Cenarios de teste - BVapp (VVTS, IFPB)

Documentacao de cenarios de teste dos requisitos funcionais do meu modulo do BVapp.

| Epic | Requisito | Caso de uso | Arquivo |
|------|-----------|-------------|---------|
| 23761 - Obtencao dos Valores Gerados nos Inversores | RF29677 - Visualizacao e exportacao grafica de geracao por periodo | UC001 | `functional_tests/test_rf29677_geracao_grafico.py` |
| 23766 - Acompanhamento de Eventos Gerados nos Inversores | RF23884 - Listagem e filtros de eventos | UC002 | `functional_tests/test_rf23884_listagem_eventos.py` |

- **Autor:** Matheus Yan Machado Santos - machado.matheus@academico.ifpb.edu.br
- **Disciplina:** Verificacao, Validacao e Testes de Software - IFPB, Campus Joao Pessoa
- **Base:** requisitos revisados a partir do backlog do OpenProject. Os pontos que os requisitos deixavam em aberto estao em [docs/DUVIDAS.md](docs/DUVIDAS.md), com a decisao adotada; essas decisoes ainda aguardam confirmacao dos stakeholders.

## Estrutura

```
bvapp-cenarios/
├── README.md
├── docs/
│   └── DUVIDAS.md                       # duvidas e decisoes adotadas
├── config/                              # reservado para a configuracao Django (etapas futuras)
└── functional_tests/
    ├── __init__.py
    ├── test_rf29677_geracao_grafico.py  # UC001
    └── test_rf23884_listagem_eventos.py # UC002
```

## Convencao

Cada arquivo traz um caso de uso por requisito, no modelo do UC001 "Manter produtos": cabecalho (titulo, objetivo, requisitos e ator), fluxo principal `[FP]`, fluxos alternativos `[A1]`, `[A2]`... e regras de negocio `[RN1]`, `[RN2]`... Os dados de teste aparecem dentro dos passos. Um fluxo alternativo pode reaproveitar outro ("O ator executa [A2]"). A referencia `[D01]` liga o trecho a uma duvida de [docs/DUVIDAS.md](docs/DUVIDAS.md). Nenhum dos requisitos e CRUD (sao visualizacao, exportacao e consulta).

## Fluxos

| Caso de uso | Fluxo principal | Fluxos alternativos |
|-------------|-----------------|---------------------|
| UC001 - Visualizar e exportar grafico de geracao por periodo | Visualizar o grafico | A1 alterar o ano, A2 escolher a usina, A3 meses sem dados, A4 linha da media, A5 exportar, A6 acesso por perfil |
| UC002 - Listar e filtrar eventos dos inversores | Listar com todos os filtros | A1 um unico campo, A2 combinar e alterar filtros, A3 sem filtros e ordem, A4 periodo, A5 busca sem resultado, A6 paginacao, A7 acesso por perfil |