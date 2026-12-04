# 0028 — Biblioteca de demonstração isolada

**Status:** Aceita
**Data:** 04/12/2026
**Rastreabilidade:** RF15, RF35, RNF06, RNF10, GQ01, GQ03 e GQ13.

## Contexto

A demonstração deve exercitar os cálculos e o assistente usando dados fictícios. Importar
esses lançamentos na biblioteca pessoal incluiria o exemplo no Resumo, na sincronização
e nos backups, além de exigir identificar todos os efeitos da importação para revertê-la.

## Decisão

As rotas `GET /v1/demo`, `GET /v1/demo/receipt` e `POST /v1/demo/agents/ask` consultam o
material versionado em `research/synthetic_data/`. O JSON é reproduzível com
`generate_demo.py` e é carregado em uma instância de biblioteca por consulta. Os serviços
de cálculo, parcelamento e orquestração são os mesmos usados pelo fluxo pessoal.
O contêiner inclui o JSON e o comprovante sintético usado no cenário.

A tela de Ajustes abre uma sessão de demonstração com o próprio chat em memória. Ao
selecionar **Limpar demonstração**, o app fecha a sessão e cancela requisições do chat
pendentes. A sessão fica fora das rotas de escrita, do histórico pessoal, do backup e
da sincronização da biblioteca pessoal.

## Consequências

O modo depende da API local e fica disponível sem configurar o Ollama para consultas
determinísticas. Importar extratos, editar lançamentos e manter histórico são ações do
fluxo pessoal.
