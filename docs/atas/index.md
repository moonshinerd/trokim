# Atas e Checkpoints da Equipe

Registro formal dos alinhamentos, dinâmicas de ideação e deliberações técnicas da equipe do **Trokim** ao longo do Challenge 2.

---

## Índice de Atas de Reunião

| Reunião | Data | Fase CBL | Pauta Central | Documento |
|---|---|---|---|---|
| **Ata 01** | 26/10/2026 | Semana 1 – *Engage* | Alinhamento inicial da Big Idea (Qualidade de Vida), brainstorming, seleção do tema de finanças pessoais e início das 10 Guiding Questions | [Acessar Ata 01](ata01.md) |
| **Ata 02** | 06/11/2026 | Semana 2 – *Investigate & Act* | Consolidação da Base de Conhecimento (20 docs), motor vetorial SQLite-Vec + FastEmbed, benchmark RAG (98,78% recall, 100% abstenção) e chat Flutter | [Acessar Ata 02](ata02.md) |
| **Ata 03** | 09/11/2026 | Semana 3 – *Investigate & Act* | Planejamento da Semana 3 (Comparação LLM x RAG), distribuição de tarefas não-bloqueantes, Milestone 2 (13/11) e métricas de alucinação | [Acessar Ata 03](ata03.md) |

---

## Checkpoints Semanais do Projeto

### Checkpoint da Semana 1 — Definições e Escopo (30/10/2026)
- **Status:** <span class="badge-must">Concluído</span>
- **Resultados Consolidados:**
  - Definição do escopo MVP: importação local de extratos OFX e faturas PDF, descartando integrações pesadas de Open Finance ([ADR 0005](../adr/0005-importacao-local-ofx-pdf.md)).
  - Documentação das 10 Guiding Questions com hipóteses e conclusões preliminares (ampliadas para 13 em 04/11/2026).
  - Matriz de riscos e mitigação em conformidade com a LGPD e cálculos determinísticos ([ADR 0004](../adr/0004-calculos-deterministicos.md)).

---

### Checkpoint da Semana 2 — Base de Conhecimento e Primeiro RAG (06/11/2026)
- **Status:** <span class="badge-must">Concluído</span>
- **Resultados Consolidados:**
  - Curadoria e catalogação de 20 documentos oficiais de órgãos reguladores (BCB, CVM, CFPB, ANPD) com metadados e hashes SHA-256 ([ADR 0006](../adr/0006-curadoria-benchmark.md)).
  - Implementação do banco vetorial local (SQLite + `sqlite-vec`), chunking semântico e embeddings multilíngues via FastEmbed ([ADR 0007](../adr/0007-banco-vetorial-embeddings.md)).
  - Benchmark automatizado com 61 consultas: 98,78% de recall@3 e 100% de abstenção ativa em perguntas fora de escopo.
  - Endpoint `POST /v1/chat/ask` integrado à interface do aplicativo Flutter com exibição de cartões de fontes e tratamento de falhas.
  - Geração de extrato OFX e fatura PDF sintéticos para validação local em conformidade estrita com a LGPD.

---

### Checkpoint da Semana 3 — Comparação LLM x RAG (16/11/2026)
- **Status:** <span class="badge-must">Concluído</span> (com pendências assumidas, listadas abaixo)
- **Resultados Consolidados:**
  - Gabarito de 30 casos e três prompts versionados ([#20](https://github.com/moonshinerd/trokim/issues/20), [ADR 0008](../adr/0008-material-comparativo-versionado.md)); framework de métricas de fidelidade factual, F1 de tokens e cobertura de conceitos ([#21](https://github.com/moonshinerd/trokim/issues/21)).
  - Cartões de evidência e auditoria no Flutter ([#22](https://github.com/moonshinerd/trokim/issues/22)); camada de síntese com `LLMProvider`, LiteLLM, Ollama e mock, e endpoints `/v1/chat/generate` e `/v1/chat/title` ([#23](https://github.com/moonshinerd/trokim/issues/23), [ADR 0009](../adr/0009-sintese-generativa-local.md)).
  - Benchmark comparativo das três abordagens ([#24](https://github.com/moonshinerd/trokim/issues/24)) e integração do chat generativo no app ([#25](https://github.com/moonshinerd/trokim/issues/25)).
  - Relatório comparativo, histórico versionado de resultados com gráficos e documentação ([#26](https://github.com/moonshinerd/trokim/issues/26)); histórico de conversas ([#44](https://github.com/moonshinerd/trokim/issues/44)) e dados reais no app ([#45](https://github.com/moonshinerd/trokim/issues/45)).
  - Resultado central: a fundamentação em evidências reduziu as alucinações confirmadas de 30,0% (piso) na LLM pura para 13,3% (RAG ingênuo) e 6,7% (Trokim estruturado); uma segunda execução mudou os números, então o ranking entre RAG ingênuo e Trokim não se sustenta ([Histórico de Resultados](../pesquisa/resultados.md)).
- **Pendências assumidas:** homologação do chat generativo em aparelho Android físico; revisão humana cega e repetição com modelos maiores; persistência dos lançamentos em SQLite. Não houve reunião de validação, então não há Ata 04.

---

### Checkpoint da Semana 4 — Sistema Multiagentes (Planejada em 16/11/2026, entrega em 18/11/2026)
- **Status:** <span class="badge-must">Concluído</span> (com pendências assumidas, listadas abaixo)
- **Planejamento:** épico [#50](https://github.com/moonshinerd/trokim/issues/50) com o contrato de mensagens dos agentes; Fase 1 (segunda 16/11) com as tarefas independentes [#51](https://github.com/moonshinerd/trokim/issues/51) a [#57](https://github.com/moonshinerd/trokim/issues/57) e Fase 2 (quarta 18/11) com as bloqueadas [#58](https://github.com/moonshinerd/trokim/issues/58) a [#61](https://github.com/moonshinerd/trokim/issues/61). Detalhes e grafo de precedência em [Planejamento](../planejamento.md#6-semana-4-sistema-multiagentes-concluida).
- **Decisões arquiteturais:** [ADR 0016](../adr/0016-arquitetura-multiagente.md) (aceita), [ADR 0019](../adr/0019-orm-e-migracoes-numeradas.md) (ORM e migrações numeradas) e [ADR 0020](../adr/0020-categorizacao-por-cnae.md) (categorização pela atividade econômica).
- **Resultados Consolidados:**
  - Quatro agentes com contrato de mensagens, orquestrador e endpoint `POST /v1/agents/ask` ([#51](https://github.com/moonshinerd/trokim/issues/51) a [#58](https://github.com/moonshinerd/trokim/issues/58)); conversa multiagente no app ([#59](https://github.com/moonshinerd/trokim/issues/59)).
  - Benchmark do multiagente como quarta abordagem nos 30 casos e em 20 cenários próprios, em execuções versionadas com os dois modelos (Qwen 2.5 de 1,5 B local e GPT-6 Luna pelo OpenRouter) ([#60](https://github.com/moonshinerd/trokim/issues/60), [Histórico de Resultados](../pesquisa/resultados.md)). Os 5 rascunhos inválidos injetados foram barrados em todas as execuções, o C30 foi retido e o C29 saiu com os números do sistema; o C27 continua respondido.
  - Importação de várias contas e categorização por formatos de vários bancos e pela atividade econômica das lojas ([#80](https://github.com/moonshinerd/trokim/issues/80)).
- **Pendências assumidas:** revisão humana dos casos sinalizados (formulários `audit_pending.json` de cada execução); política de escopo para previsões de preço (C27); persistência dos lançamentos em SQLite; homologação em aparelho Android físico. Não houve reunião de validação, então não há ata desta semana.


---

### Checkpoint da Semana 5 — Multimodalidade (Planejada em 23/11/2026, entrega em 30/11/2026)
- **Status:** <span class="badge-must">Concluído</span> (com pendências assumidas, listadas abaixo)
- **Planejamento:** épico [#86](https://github.com/moonshinerd/trokim/issues/86) com o contrato do documento extraído; Fase 1 com as tarefas independentes [#87](https://github.com/moonshinerd/trokim/issues/87) a [#94](https://github.com/moonshinerd/trokim/issues/94) e Fase 2 com [#95](https://github.com/moonshinerd/trokim/issues/95) a [#99](https://github.com/moonshinerd/trokim/issues/99). Detalhes em [Planejamento](../planejamento.md#7-semana-5-multimodalidade-concluida).
- **Decisões arquiteturais:** [ADR 0021](../adr/0021-visao-e-ocr-modulares.md) (visão e OCR modulares), [ADR 0022](../adr/0022-registro-de-perfis-e-niveis-de-suporte.md) (perfis de banco e níveis de suporte), [ADR 0023](../adr/0023-contexto-do-usuario-no-chat.md) (contexto do usuário no chat) e [ADR 0026](../adr/0026-confirmacao-e-consulta-de-documentos.md) (confirmação e consulta de documentos).
- **Resultados Consolidados:**
  - Leitura de foto ou PDF de fatura, comprovante de Pix e boleto, com OCR local por padrão, visão opcional (remota só com consentimento) e revisão do usuário antes de virar lançamento.
  - Mais bancos com tutorial (PicPay e Mercado Pago testados; Inter, C6 e Itaú experimentais) e chat respondendo sobre contas, parcelas e dívidas do usuário.
  - Benchmark de OCR, VLM local e VLM remota em 40 documentos e 20 cenários de chat ([Histórico de Resultados](../pesquisa/resultados.md#11-semana-5-motores-de-leitura-e-chat-com-os-dados-do-usuario)): abstenção em 100% dos ilegíveis; acerto por campo de 82,5% e 77,2%, abaixo da meta de 90% (os erros são espaço e acento em nomes; os números acertam 100%); 32 de 32 valores certos no cálculo do chat.
  - Homologação ([#100](https://github.com/moonshinerd/trokim/issues/100)) no Chrome emulando um Pixel 7, com 26 capturas; entrega pela tag `entrega-5`.
- **Pendências assumidas:** APK em aparelho Android físico; revisão humana cega; repetição das execuções; datas no formato brasileiro ainda retidas pelo validador. Não houve reunião de validação, então não há ata desta semana.

---

### Checkpoint da Semana 6 — Integração Completa (30/11/2026 a 04/12/2026)
- **Status:** <span class="badge-must">Concluído</span>
- **Decisões arquiteturais:** [ADR 0024](../adr/0024-persistencia-local-e-backup-criptografado.md) (persistência local e backup cifrado) e [ADR 0025](../adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md) (armazenamento no aparelho e API sem estado).
- **Resultados Consolidados:**
  - Aplicação ponta a ponta (Flutter + FastAPI + RAG + banco vetorial + multiagente + multimodal), consolidada na `main` pelos PRs #121, #122 e #123 ([Planejamento](../planejamento.md#8-semana-6-integracao-completa-concluida)).
  - Biblioteca financeira cifrada no aparelho com AES-256-GCM, restaurada à API ao abrir o app ([#104](https://github.com/moonshinerd/trokim/issues/104)).
  - CI verde nos quatro jobs (API, pesquisa, aplicativo e documentação).
- **Pendências assumidas:** a [#105](https://github.com/moonshinerd/trokim/issues/105) (pendências de pesquisa herdadas da Semana 4) e a homologação em aparelho físico passaram para a Semana 7. Não houve reunião de validação, então não há ata desta semana.

---

### Checkpoint da Semana 7 — Testes e Refinamento (07/12/2026 a 11/12/2026)
- **Status:** código, relatório e release concluídos; apresentação final a realizar
- **Planejamento:** épico [#125](https://github.com/moonshinerd/trokim/issues/125), com a Fase 1 ([#126](https://github.com/moonshinerd/trokim/issues/126) a [#133](https://github.com/moonshinerd/trokim/issues/133) e a herdada [#105](https://github.com/moonshinerd/trokim/issues/105)) e a Fase 2 ([#134](https://github.com/moonshinerd/trokim/issues/134) a [#137](https://github.com/moonshinerd/trokim/issues/137)), todas fechadas. Detalhes em [Planejamento](../planejamento.md#9-semana-7-testes-e-refinamento-entrega-final).
- **Decisões arquiteturais:** [ADR 0027](../adr/0027-cenarios-health-e-modo-degradado.md) (cenários, health e modo degradado) e [ADR 0028](../adr/0028-biblioteca-de-demonstracao-isolada.md) (biblioteca de demonstração isolada).
- **Resultados Consolidados:**
  - Homologação do APK de release num Galaxy `SM-S721B` ([#127](https://github.com/moonshinerd/trokim/issues/127)), avaliação final consolidada ([#128](https://github.com/moonshinerd/trokim/issues/128), [tabela final](../pesquisa/resultados.md#12-semana-7-avaliacao-final-consolidada)), [Segurança, privacidade e riscos](../seguranca-e-riscos.md) ([#129](https://github.com/moonshinerd/trokim/issues/129)), cenários orçamentários ([#130](https://github.com/moonshinerd/trokim/issues/130)), primeira abertura e estado offline ([#131](https://github.com/moonshinerd/trokim/issues/131)), `make up` com health detalhado e modo degradado ([#132](https://github.com/moonshinerd/trokim/issues/132)) e modo demonstração ([#133](https://github.com/moonshinerd/trokim/issues/133)).
  - [Relatório final](../relatorio-final.md), [roteiro e plano B da apresentação](../roteiro-apresentacao.md) e revisão geral do MkDocs.
  - Release [`v1.0.0`](https://github.com/moonshinerd/trokim/releases/tag/v1.0.0) em 07/12/2026, validada em clone limpo (API 890 testes, pesquisa 293, app 341), com APK, relatório em PDF e vídeo de reserva.
- **Pendências assumidas:** a apresentação final e os dois ensaios cronometrados ainda não aconteceram; a homologação da instalação por pessoa de fora do projeto e a revisão humana das três rodadas finais (a da #105 foi feita, com 120 respostas) ficaram como limitações aceitas, sem issue. Não houve reunião de validação, então não há ata desta semana.
