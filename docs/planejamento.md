# Planejamento e Roadmap do Projeto

O desenvolvimento do **Trokim** segue a metodologia **Challenge Based Learning (CBL)** ao longo de 7 semanas, alinhado à disciplina TIC-IA 2026.

---

## 1. Roadmap Oficial das 7 Semanas

| Semana | Foco Temático | Entregável Oficial | Status no Trokim | Período |
|:---:|---|---|:---:|:---:|
| **Semana 1** | Problema, stakeholders, riscos e métricas | Pacote de definição do projeto (cenário, personas, requisitos v1.0.0, riscos, premissas e EQ) | <span class="badge-must">Concluído</span> | 26/10 a 30/10 |
| **Semana 2** | Base de conhecimento e recuperação | **Base de conhecimento + protótipo de recuperação:** Base curada com 20 documentos-fonte; chunking semântico; embeddings FastEmbed 384d; banco SQLite-Vec; chat Flutter e benchmark (98,78% Recall@3) | <span class="badge-must">Concluído</span> | 02/11 a 06/11 |
| **Semana 3** | **Comparação LLM x RAG** | **Assistente baseado em evidências + relatório comparativo:** Avaliação empírica estruturada (LLM pura vs. LLM + RAG ingênuo vs. LLM + RAG estruturado do Trokim), métricas de alucinação e síntese generativa | <span class="badge-must">Concluído</span> | **09/11 a 13/11** |
| **Semana 4** | Sistema multiagentes | Primeiro protótipo multiagente (Research, Analysis, Validation e Communication Agent) | <span class="badge-must">Concluída</span> | 16/11 a 20/11 |
| **Semana 5** | Multimodalidade | Assistente multimodal (leitura de faturas PDF, extratos e comprovantes em imagem) | <span class="badge-must">Concluída</span> (homologada no Chrome emulando Android; aparelho físico na Semana 7) | 23/11 a 27/11 |
| **Semana 6** | Integração completa | Aplicação funcional ponta a ponta (Flutter + FastAPI + RAG + Banco Vetorial + Multiagente + Multimodal + biblioteca cifrada no aparelho) | <span class="badge-must">Concluída</span> | 30/11 a 04/12 |
| **Semana 7** | Testes e refinamento | Apresentação final, relatório final e entrega consolidada do projeto e repositório | Código, relatório e release `v1.0.0` concluídos (07/12); apresentação final e ensaios a realizar | 07/12 a 11/12 |

---

## 2. Detalhamento da Semana 3 (Concluída em 16/11/2026)

Conforme a ementa oficial do Challenge 2, o entregável da **Semana 3 (09/11 a 13/11)** é:

> **ENTREGA DA SEMANA 3:** *Comparação LLM x RAG — Respostas baseadas em evidências: Assistente baseado em evidências + relatório comparativo avaliando LLM pura vs. LLM com RAG ingênuo vs. LLM com RAG estruturado do Trokim, com métricas de alucinação factual, relevância e abstenção ética.*

### Checklist de Cobertura da Entrega 3 (Prazo: Sexta-feira, 13/11/2026)

- [x] **Prompts Versionados da Semana 3:** Templates estruturados em `api/app/prompts/` cobrindo LLM pura (`prompt_llm_pure_v1.txt`), RAG ingênuo (`prompt_naive_rag_v1.txt`) e Trokim estruturado (`prompt_trokim_grounded_v1.txt`).
- [x] **Gabarito Empírico de 30 Perguntas:** Dataset `questions_comparison.json` contendo dúvidas conceituais, cenários cotidianos e armadilhas deliberadas de alucinação financeira.
- [x] **Framework de Métricas de Alucinação:** Script `eval_comparison.py` com cálculo de Token-level F1 (SQuAD), Concept Coverage Recall, Factual Inconsistency Rate (%) e Abstention F1.
- [x] **Camada de Síntese Generativa Local-First:** Port abstrato `LLMProvider` com adaptadores LiteLLM (padrão), Ollama local e Mock para testes determinísticos ([ADR 0009](adr/0009-sintese-generativa-local.md)).
- [x] **Endpoint REST Tipado:** `POST /v1/chat/generate` retornando resposta sintetizada, evidências citadas e status de fundamentação.
- [x] **Interface Mobile com Cartões de Evidência:** Módulo no Flutter com visualização nativa de citações, score de confiança e links governamentais clicáveis.
- [x] **Relatório Comparativo Formal:** Publicação em `docs/pesquisa/comparacao-llm-rag.md` com tabelas, gráficos e análise de casos de alucinação, e resultados auditáveis em `research/rag_benchmark/results/comparison/`.
- [x] **ADRs 0008 e 0009:** Material comparativo versionado ([0008](adr/0008-material-comparativo-versionado.md)) e síntese generativa local com limites de fundamentação ([0009](adr/0009-sintese-generativa-local.md)).

**Pendências assumidas da Semana 3** (não bloqueiam a entrega, mas não estão concluídas):

- Homologação ponta a ponta do chat generativo em aparelho Android real, com o roteiro de `mobile/VALIDACAO_CHAT_GENERATIVO.md`.
- Revisão humana independente e cega das respostas do experimento comparativo e repetição com modelos maiores e várias execuções.
- ~~Persistência em SQLite dos lançamentos importados (hoje ficam na memória da API; [ADR 0015](adr/0015-dados-reais-importacao-e-endereco-da-api.md))~~: resolvida pela [ADR 0024](adr/0024-persistencia-local-e-backup-criptografado.md) ([#102](https://github.com/moonshinerd/trokim/issues/102)) e evoluída para biblioteca cifrada no aparelho na [ADR 0025](adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md) ([#104](https://github.com/moonshinerd/trokim/issues/104)).
- Ata 04 só será criada quando houver reunião de validação efetivamente realizada.

### Entregas de Interface (fora do checklist da ementa)

Redesenho da identidade visual do app e do MkDocs, centralizado no PR #43: paleta Champagne, Tidewater e Fortuna Gold com tema claro/escuro pelo sistema ([#38](https://github.com/moonshinerd/trokim/issues/38)), aba de Ajustes ([#39](https://github.com/moonshinerd/trokim/issues/39)), abertura com moeda 3D e mascote onça-pintada ([#40](https://github.com/moonshinerd/trokim/issues/40)), rolagem sem esticar e toolchain Android ([#41](https://github.com/moonshinerd/trokim/issues/41)) e MkDocs repaginado ([#42](https://github.com/moonshinerd/trokim/issues/42)). Registradas nas ADRs 0009 a 0012 e nos requisitos RF15, RNF10 e RNF11. O histórico de conversas com título gerado pelo LLM local (RF16, [#44](https://github.com/moonshinerd/trokim/issues/44)) foi implementado na sequência.

---

## 3. Planejamento Operacional: Estratégia de Não-Ociosidade

Para garantir que nenhum membro da equipe fique ocioso aguardando entregas de terceiros, a sprint da Semana 3 foi estruturada em **duas fases estritas**:

1. **Fase 1 (Início Imediato em Paralelo — Tarefas Não-Bloqueantes):** Cada um dos 4 membros da equipe possui uma tarefa independente atribuída no GitHub, podendo iniciar a implementação simultaneamente na segunda-feira.
2. **Fase 2 (Integração e Fechamento — Tarefas Bloqueantes):** Conforme as bases de prompts, métricas, UI mobile e backend são concluídas, a equipe integra o benchmark experimental, a conexão ponta a ponta e a documentação final.

```mermaid
flowchart TD
    subgraph "Fase 1: Início Imediato em Paralelo (NÃO-BLOQUEANTES)"
        T20["#20 Prompts Versionados & Gabarito<br/><b>@gabrielcrzojo</b>"]
        T21["#21 Framework de Métricas & Alucinação<br/><b>@rebecaboncaputo</b>"]
        T22["#22 Interface de Auditoria no Flutter<br/><b>@Luix3005</b>"]
        T23["#23 Camada de Síntese & Port LLM<br/><b>@moonshinerd</b>"]
    end

    subgraph "Fase 2: Integração & Validação (BLOQUEANTES)"
        T24["#24 Benchmark Experimental Comparativo<br/><b>@rebecaboncaputo + @moonshinerd</b>"]
        T25["#25 Integração Ponta a Ponta no Mobile<br/><b>@zainoca + @gabrielcrzojo</b>"]
        T26["#26 Relatório Comparativo, ADR 0008 & Docs<br/><b>@moonshinerd + @gabrielcrzojo</b>"]
    end

    T20 -->|bloqueia| T24
    T21 -->|bloqueia| T24
    T23 -->|bloqueia| T24

    T22 -->|bloqueia| T25
    T23 -->|bloqueia| T25

    T24 -->|bloqueia| T26
    T25 -->|bloqueia| T26
```

---

## 4. Matriz de Tarefas, Responsabilidades e Issues (Milestone 2)

Todas as tarefas estão formalizadas no GitHub e vinculadas à **Milestone "Semana 3 — Comparação LLM x RAG (Respostas Baseadas em Evidências)"**, com prazo original em **13/11/2026**. A milestone foi encerrada em 16/11/2026, com todas as issues fechadas:

| Issue | Escopo / Título no GitHub | Responsável Primário | Tipo de Precedência | Dependência Técnica | Status |
|:---:|---|:---:|:---:|---|:---:|
| [#20](https://github.com/moonshinerd/trokim/issues/20) | Curadoria do gabarito comparativo e prompts versionados da semana 3 | @gabrielcrzojo | **Não-bloqueante** | Nenhuma (Início imediato) | Concluída |
| [#21](https://github.com/moonshinerd/trokim/issues/21) | Framework de avaliação de alucinação e métricas comparativas | @rebecaboncaputo | **Não-bloqueante** | Nenhuma (Início imediato) | Concluída |
| [#22](https://github.com/moonshinerd/trokim/issues/22) | Interface de auditoria de evidências e comparador de respostas no Flutter | @Luix3005 | **Não-bloqueante** | Nenhuma (Início imediato) | Concluída |
| [#23](https://github.com/moonshinerd/trokim/issues/23) | Camada de síntese generativa (port LLMProvider, Ollama/Mock e endpoint) | @moonshinerd | **Não-bloqueante** | Nenhuma (Início imediato) | Concluída |
| [#24](https://github.com/moonshinerd/trokim/issues/24) | Benchmark experimental comparativo (LLM pura vs. Naive RAG vs. Trokim) | @rebecaboncaputo, @moonshinerd | **Bloqueante** | **Bloqueada por #20, #21 e #23** | Concluída |
| [#25](https://github.com/moonshinerd/trokim/issues/25) | Integração ponta a ponta do chat generativo fundamentado com o backend | @zainoca, @gabrielcrzojo | **Bloqueante** | **Bloqueada por #22 e #23** | Concluída |
| [#26](https://github.com/moonshinerd/trokim/issues/26) | Relatório comparativo LLM x RAG, ADR 0008 e atualização no MkDocs | @moonshinerd, @gabrielcrzojo | **Bloqueante** | **Bloqueada por #24 e #25** | Concluída |

---

## 5. Histórico e Entregáveis Concluídos (Semanas 1 a 3)

### Semana 3 — Comparação LLM x RAG (Concluída em 16/11/2026)
- [x] Gabarito de 30 casos, três prompts versionados, framework de métricas e camada de síntese generativa (`LLMProvider` com LiteLLM, Ollama e mock) com os endpoints `/v1/chat/generate` e `/v1/chat/title` ([ADR 0008](adr/0008-material-comparativo-versionado.md), [ADR 0009](adr/0009-sintese-generativa-local.md)).
- [x] Benchmark das três abordagens: alucinações confirmadas de 30,0% (piso, LLM pura) para 13,3% (RAG ingênuo) e 6,7% (Trokim estruturado); uma segunda execução mudou os números, então o ranking entre RAG ingênuo e Trokim não se sustenta ([Histórico de Resultados](pesquisa/resultados.md)).
- [x] App com chat generativo, fontes clicáveis, histórico de conversas, resumo e extratos com dados reais e importação de OFX e PDF ([ADR 0014](adr/0014-historico-de-conversas-e-titulos.md), [ADR 0015](adr/0015-dados-reais-importacao-e-endereco-da-api.md)).
- [x] Pendências assumidas: homologação em aparelho Android físico, revisão humana cega, persistência dos lançamentos em SQLite.

### Semana 2 — Base de Conhecimento e Primeiro RAG (Concluída em 06/11/2026)
- [x] Curadoria de 20 documentos oficiais regulatórios (BCB, CVM, CFPB, ANPD) com catálogo e hashes SHA-256 ([ADR 0006](adr/0006-curadoria-benchmark.md)).
- [x] Banco vetorial local com `sqlite-vec` (tabela virtual `vec0`) e embeddings FastEmbed multilíngues de 384 dimensões ([ADR 0007](adr/0007-banco-vetorial-embeddings.md)).
- [x] Busca híbrida densa/léxica com calibração α = 0,3 atingindo 98,78% de Recall@3 e 100% de abstenção ética.
- [x] Endpoint `POST /v1/chat/ask` tipado e interface conversacional inicial no Flutter.
- [x] Gerador sintético de extratos OFX e faturas PDF aderente à LGPD em `research/synthetic_data/`.

### Semana 1 — Concepção e Fundamentos (Concluída em 30/10/2026)
- [x] Definição da Essential Question e 10 Guiding Questions (GQ01 a GQ10), ampliadas para 13 (GQ11 a GQ13) em 04/11/2026.
- [x] Matriz de riscos e mitigação, requisitos MoSCoW e modelagem C4 Model (Nível 2).
- [x] Formalização das ADRs 0001 a 0005.

---

## 6. Semana 4 — Sistema Multiagentes (Concluída)

O entregável oficial da **Semana 4 (16/11 a 20/11)** é o *primeiro protótipo multiagente* (Research, Analysis, Validation e Communication Agent). A equipe entrega na **quarta-feira, 18/11/2026**. Todas as tarefas estão na milestone **"Semana 4 — Sistema Multiagentes (Primeiro Protótipo)"**, com o épico [#50](https://github.com/moonshinerd/trokim/issues/50) e o contrato de mensagens dos agentes; a decisão arquitetural está na [ADR 0016](adr/0016-arquitetura-multiagente.md) e a especificação, em [Agentes](agentes/index.md).

**Hipótese a testar:** o sistema multiagente reduz as falhas dos casos C27, C29 e C30 da Semana 3 sem perder cobertura de conceitos. A medição entra no [Histórico de Resultados](pesquisa/resultados.md) como uma nova execução versionada.

### 6.1 Cronograma

| Quando | O que | Issues |
|---|---|---|
| **Segunda 16/11** | **Fase 1:** tarefas independentes, todas em paralelo | [#51](https://github.com/moonshinerd/trokim/issues/51), [#52](https://github.com/moonshinerd/trokim/issues/52), [#53](https://github.com/moonshinerd/trokim/issues/53), [#54](https://github.com/moonshinerd/trokim/issues/54), [#55](https://github.com/moonshinerd/trokim/issues/55), [#56](https://github.com/moonshinerd/trokim/issues/56) e (opcional) [#57](https://github.com/moonshinerd/trokim/issues/57) |
| **Terça 17/11** | Revisão cruzada e merge dos PRs da Fase 1; quem estiver desbloqueado adianta a Fase 2 | revisão dos PRs |
| **Quarta 18/11** | **Fase 2:** tarefas bloqueadas, integração, benchmark, documentação e **entrega** | [#58](https://github.com/moonshinerd/trokim/issues/58), [#59](https://github.com/moonshinerd/trokim/issues/59), [#60](https://github.com/moonshinerd/trokim/issues/60), [#61](https://github.com/moonshinerd/trokim/issues/61) |

```mermaid
flowchart TD
    subgraph "Fase 1: segunda (independentes)"
        A["#51 Contratos e orquestrador<br/><b>@moonshinerd</b>"]
        B["#52 Research Agent<br/><b>@gabrielcrzojo</b>"]
        C["#53 Analysis Agent<br/><b>@gabrielcrzojo</b>"]
        D["#54 Validation Agent<br/><b>@rebecaboncaputo</b>"]
        E["#55 Communication Agent<br/><b>@Luix3005</b>"]
        F["#56 Gabarito multiagente<br/><b>@zainoca</b>"]
        G["#57 Protótipo no MkDocs (opcional)<br/><b>@Luix3005</b>"]
    end
    subgraph "Fase 2: quarta (bloqueadas)"
        H["#58 Endpoint e integração<br/><b>@moonshinerd + @gabrielcrzojo</b>"]
        I["#59 Mobile: trilha dos agentes<br/><b>@zainoca + @Luix3005</b>"]
        J["#60 Benchmark multiagente<br/><b>@rebecaboncaputo + @gabrielcrzojo</b>"]
        K["#61 Docs e Entrega 4<br/><b>@moonshinerd + @Luix3005</b>"]
    end
    A -->|bloqueia| H
    B -->|bloqueia| H
    C -->|bloqueia| H
    D -->|bloqueia| H
    E -->|bloqueia| H
    H -->|bloqueia| I
    F -->|bloqueia| J
    H -->|bloqueia| J
    I -->|bloqueia| K
    J -->|bloqueia| K
```

### 6.2 Matriz de tarefas e responsabilidades

| Issue | Escopo | Responsável | Fase | Precedência | Estimativa |
|:---:|---|:---:|:---:|---|:---:|
| [#51](https://github.com/moonshinerd/trokim/issues/51) | Contratos dos agentes e orquestrador | @moonshinerd | 1 | **Não-bloqueante** | 3 h |
| [#52](https://github.com/moonshinerd/trokim/issues/52) | Research Agent (evidências e abstenção) | @gabrielcrzojo | 1 | Contratos da **#51** necessários; dependência atendida | 1,5 h |
| [#53](https://github.com/moonshinerd/trokim/issues/53) | Analysis Agent (cálculos determinísticos) | @gabrielcrzojo | 1 | **Não-bloqueante** | 3 h |
| [#54](https://github.com/moonshinerd/trokim/issues/54) | Validation Agent (números, citações, escopo) | @rebecaboncaputo | 1 | **Não-bloqueante** | 3 h |
| [#55](https://github.com/moonshinerd/trokim/issues/55) | Communication Agent (redação com prompt versionado) | @Luix3005 | 1 | **Não-bloqueante** | 2,5 h |
| [#56](https://github.com/moonshinerd/trokim/issues/56) | Gabarito multiagente de 20 cenários | @zainoca | 1 | **Não-bloqueante** | 3 h |
| [#57](https://github.com/moonshinerd/trokim/issues/57) | Protótipo visual do app no MkDocs (opcional) | @Luix3005 | 1 | **Não-bloqueante**, P2 | 4 h |
| [#58](https://github.com/moonshinerd/trokim/issues/58) | Endpoint `POST /v1/agents/ask` e integração | @moonshinerd, @gabrielcrzojo | 2 | **Bloqueada por [#51](https://github.com/moonshinerd/trokim/issues/51) a [#55](https://github.com/moonshinerd/trokim/issues/55)** | 3 h |
| [#59](https://github.com/moonshinerd/trokim/issues/59) | Mobile: modo multiagente e trilha dos agentes | @zainoca, @Luix3005 | 2 | **Bloqueada por [#58](https://github.com/moonshinerd/trokim/issues/58)** | 4 h |
| [#60](https://github.com/moonshinerd/trokim/issues/60) | Benchmark multiagente contra o Trokim estruturado | @rebecaboncaputo, @gabrielcrzojo | 2 | **Bloqueada por [#56](https://github.com/moonshinerd/trokim/issues/56) e [#58](https://github.com/moonshinerd/trokim/issues/58)** | 4 h |
| [#61](https://github.com/moonshinerd/trokim/issues/61) | Docs, ADR 0016 final e guia da Entrega 4 | @moonshinerd, @Luix3005 | 2 | **Bloqueada por [#59](https://github.com/moonshinerd/trokim/issues/59) e [#60](https://github.com/moonshinerd/trokim/issues/60)** | 4 h |

**Revisão cruzada** (1 aprovação de outro membro por PR): [#51](https://github.com/moonshinerd/trokim/issues/51) por @rebecaboncaputo, [#52](https://github.com/moonshinerd/trokim/issues/52) por @moonshinerd, [#53](https://github.com/moonshinerd/trokim/issues/53) por @zainoca, [#54](https://github.com/moonshinerd/trokim/issues/54) por @Luix3005, [#55](https://github.com/moonshinerd/trokim/issues/55) por @zainoca, [#56](https://github.com/moonshinerd/trokim/issues/56) por @rebecaboncaputo e [#57](https://github.com/moonshinerd/trokim/issues/57) por @zainoca.

O [Research Agent](agentes/research-agent.md) depende dos contratos da #51, apesar da
classificação inicial de tarefa não bloqueante. Essa dependência foi atendida pela
PR #65: a #52 usa os modelos e o orquestrador reais, sem duplicá-los nem suspender
seus testes. Consultas de gastos pessoais mantêm a recusa atual até o alinhamento
com Analysis e orquestrador na integração (#50/#58).

### 6.3 MkDocs sempre atualizado

Cada issue exige a atualização do MkDocs **no mesmo PR**, e o PR não é mergeado sem isso (regra no `AGENTS.md`, no template de PR e no de tarefa). Para não haver conflito, cada issue edita só as suas páginas:

| Issue | Páginas do MkDocs que ela atualiza |
|:---:|---|
| [#51](https://github.com/moonshinerd/trokim/issues/51) | [Orquestrador](agentes/orquestrador.md), [Mapa do Sistema](arquitetura/mapa-do-sistema.md) (fluxo multiagente), [ADR 0016](adr/0016-arquitetura-multiagente.md) (se o contrato mudar) |
| [#52](https://github.com/moonshinerd/trokim/issues/52) | [Research Agent](agentes/research-agent.md), [Base RAG](rag/index.md) (se tocar a política de escopo) |
| [#53](https://github.com/moonshinerd/trokim/issues/53) | [Analysis Agent](agentes/analysis-agent.md), [ADR 0004](adr/0004-calculos-deterministicos.md) (nota) |
| [#54](https://github.com/moonshinerd/trokim/issues/54) | [Validation Agent](agentes/validation-agent.md), [Comparação LLM × RAG](pesquisa/comparacao-llm-rag.md) (se a heurística diferir) |
| [#55](https://github.com/moonshinerd/trokim/issues/55) | [Communication Agent](agentes/communication-agent.md), [Guia de Uso](guia-de-uso.md) (se criar variável de configuração) |
| [#56](https://github.com/moonshinerd/trokim/issues/56) | [Gabarito Multiagente](pesquisa/gabarito-multiagente.md), [ADR 0008](adr/0008-material-comparativo-versionado.md) (nota) |
| [#57](https://github.com/moonshinerd/trokim/issues/57) | `docs/prototipo.md` (nova) e o menu |
| [#58](https://github.com/moonshinerd/trokim/issues/58) | [Agentes](agentes/index.md) (endpoint), [Guia de Uso](guia-de-uso.md) (seção da API), [Arquitetura](arquitetura/index.md) |
| [#59](https://github.com/moonshinerd/trokim/issues/59) | [Guia de Uso](guia-de-uso.md) (seção do app), `mobile/README.md` |
| [#60](https://github.com/moonshinerd/trokim/issues/60) | [Histórico de Resultados](pesquisa/resultados.md) (nova execução e gráficos), [Gabarito Multiagente](pesquisa/gabarito-multiagente.md) |
| [#61](https://github.com/moonshinerd/trokim/issues/61) | **Varredura final de todo o MkDocs**: ADR 0016 aceita, requisitos, planejamento, glossário, apresentação e atas |

### 6.4 Situação ao fim da semana (18/11)

As da Fase 1 e as #58 e #59 entraram nos PRs de cada responsável; o PR da Entrega 4
([#84](https://github.com/moonshinerd/trokim/pull/84)), que também incorporou o PR
[#85](https://github.com/moonshinerd/trokim/pull/85) com as correções do protocolo do benchmark,
fecha as restantes:

| Issue | Situação |
|:---:|---|
| [#51](https://github.com/moonshinerd/trokim/issues/51) a [#59](https://github.com/moonshinerd/trokim/issues/59) | Concluídas e mergeadas |
| [#60](https://github.com/moonshinerd/trokim/issues/60) | Concluída: multiagente como quarta abordagem nos 30 casos e nos 20 cenários, em cinco execuções versionadas com dois modelos, duas delas com o protocolo corrigido do PR #85 ([Histórico de Resultados](pesquisa/resultados.md)) |
| [#61](https://github.com/moonshinerd/trokim/issues/61) | Concluída: ADR 0016 aceita, varredura do MkDocs e guia "Entrega 4" |
| [#80](https://github.com/moonshinerd/trokim/issues/80) | Concluída: importação de várias contas (PR #81) e categorização por formatos de vários bancos e por atividade econômica ([ADR 0020](adr/0020-categorizacao-por-cnae.md)) |
| [#50](https://github.com/moonshinerd/trokim/issues/50) | Épico encerrado com a milestone |

Na mesma entrega, os bancos SQLite passaram a usar ORM e migrações numeradas
([ADR 0019](adr/0019-orm-e-migracoes-numeradas.md)), e o índice de CNPJs passou a ser versionado
comprimido e preparado por `make build` ([ADR 0020](adr/0020-categorizacao-por-cnae.md)).

**Pendências assumidas para a Semana 5:**

- revisão humana dos casos sinalizados de cada execução (formulários `audit_pending.json`, ainda
  sem revisor);
- política de escopo que reconheça previsões de preço (C27) e redação que aceite paráfrase com
  citação verificada, em vez de só frases literais;
- ~~persistência dos lançamentos em SQLite (hoje ficam em memória na API)~~: resolvida em 23/11 pela [ADR 0024](adr/0024-persistencia-local-e-backup-criptografado.md) ([#102](https://github.com/moonshinerd/trokim/issues/102));
- homologação do app em aparelho Android físico.

---

## 7. Semana 5 — Multimodalidade (Concluída)

O entregável oficial da **Semana 5 (23/11 a 27/11)** é o *agente multimodal*: o Trokim passa a ler **foto ou PDF escaneado** de fatura, comprovante de Pix e boleto, extrai os campos, valida por código e **mostra ao usuário para revisão antes de virar lançamento**. A equipe deixa **tudo pronto na quarta-feira, 25/11/2026** e **entrega até a segunda-feira, 30/11, às 8h00**, na pasta da equipe no Teams (canal "Segundo Desafio"). O texto da entrega pede, no mínimo, **duas modalidades** (aqui, texto no chat e imagem ou PDF no agente de documento), a documentação de **modalidades suportadas, limitações conhecidas e casos de falha com mitigação**, e uma **demonstração** de um fluxo com duas modalidades que mostre como a informação vira resposta. As tarefas estão na milestone **"Semana 5 — Multimodalidade (Agente Multimodal)"**, com o épico [#86](https://github.com/moonshinerd/trokim/issues/86) e o contrato do documento extraído.

Além do entregável, a semana leva duas frentes do projeto: **suporte a mais bancos, com tutorial** (PicPay e Mercado Pago testados com arquivos reais; Inter, C6 e Itaú como **experimentais**) e o **chat respondendo sobre as contas, parcelas e dívidas** que o usuário importou.

**Hipóteses a medir:** (1) acerto por campo de pelo menos 90% em documentos legíveis; (2) abstenção em 100% das imagens ilegíveis, sem campo inventado; (3) comparação entre OCR local, VLM local e VLM via OpenRouter (nuvem só com dado sintético); (4) o chat acerta os números de conta, parcela e dívida contra o `CalculationService`, sem número inventado.

**Decisões de projeto:** motores de leitura **modulares** atrás de portas (`OcrProvider` e `VisionProvider`, no padrão do `LLMProvider`), OCR local por padrão, VLM opcional pela camada LiteLLM (Ollama local ou OpenRouter) e **provedor remoto só com consentimento explícito**. ADRs previstas: 0021 (visão e OCR modulares), 0022 (registro de perfis de banco e níveis de suporte) e 0023 (contexto do usuário no chat).

### 7.1 Cronograma

| Quando | O que | Issues |
|---|---|---|
| **Segunda 23/11** | **Fase 1:** tarefas independentes, todas em paralelo | [#87](https://github.com/moonshinerd/trokim/issues/87), [#88](https://github.com/moonshinerd/trokim/issues/88), [#89](https://github.com/moonshinerd/trokim/issues/89), [#90](https://github.com/moonshinerd/trokim/issues/90), [#91](https://github.com/moonshinerd/trokim/issues/91), [#92](https://github.com/moonshinerd/trokim/issues/92), [#93](https://github.com/moonshinerd/trokim/issues/93), [#94](https://github.com/moonshinerd/trokim/issues/94) |
| **Terça 24/11** | Revisão cruzada e merge da Fase 1; quem estiver desbloqueado adianta a Fase 2 | revisão dos PRs |
| **Quarta 25/11** | **Fase 2:** integração, benchmark, documentação e **tudo pronto** (corte às 18h) | [#95](https://github.com/moonshinerd/trokim/issues/95), [#96](https://github.com/moonshinerd/trokim/issues/96), [#97](https://github.com/moonshinerd/trokim/issues/97), [#98](https://github.com/moonshinerd/trokim/issues/98), [#99](https://github.com/moonshinerd/trokim/issues/99) |
| **Quinta 26/11** | Homologação em aparelho Android real, correções e ensaio | [#100](https://github.com/moonshinerd/trokim/issues/100) |
| **Sexta 27/11 a domingo 29/11** | Margem de segurança: ensaio, correção do que quebra a demonstração e conferência do envio (sem funcionalidade nova) | — |
| **Segunda 30/11, 8h00** | **Entrega** no Teams | — |

```mermaid
flowchart TD
    subgraph "Fase 1: segunda e terça (independentes)"
        A["#87 Portas de visão e OCR<br/><b>@moonshinerd</b>"]
        B["#88 Agente de documento<br/><b>@gabrielcrzojo</b>"]
        C["#89 Validação dos campos<br/><b>@rebecaboncaputo</b>"]
        D["#90 Dataset multimodal sintético<br/><b>@rebecaboncaputo</b>"]
        E["#91 Mobile: captura e revisão<br/><b>@Luix3005</b>"]
        F["#92 PicPay, Mercado Pago e mais bancos<br/><b>@moonshinerd</b>"]
        G["#93 Tutoriais e bancos suportados<br/><b>@zainoca + @Luix3005</b>"]
        H["#94 Consultas sobre os dados do usuário<br/><b>@rebecaboncaputo</b>"]
    end
    subgraph "Fase 2: quarta (bloqueadas)"
        I["#95 Chat com contas e dívidas<br/><b>@gabrielcrzojo + @moonshinerd</b>"]
        J["#96 Endpoint de documentos<br/><b>@moonshinerd + @gabrielcrzojo</b>"]
        K["#97 Mobile: chat com contexto e documento<br/><b>@Luix3005 + @zainoca</b>"]
        L["#98 Benchmark multimodal e do chat<br/><b>@rebecaboncaputo + @gabrielcrzojo</b>"]
        M["#99 Docs e Entrega 5<br/><b>@moonshinerd + @zainoca</b>"]
    end
    A -->|bloqueia| J
    B -->|bloqueia| J
    C -->|bloqueia| J
    H -->|bloqueia| I
    I -->|bloqueia| K
    J -->|bloqueia| K
    E -->|bloqueia| K
    D -->|bloqueia| L
    I -->|bloqueia| L
    J -->|bloqueia| L
    K -->|bloqueia| M
    L -->|bloqueia| M
```

### 7.2 Matriz de tarefas e responsabilidades

| Issue | Escopo | Responsável | Fase | Precedência | Estimativa |
|:---:|---|:---:|:---:|---|:---:|
| [#87](https://github.com/moonshinerd/trokim/issues/87) | Portas `OcrProvider` e `VisionProvider`, adaptadores e ADR 0021 | @moonshinerd | 1 | **Não-bloqueante** | 3,5 h |
| [#88](https://github.com/moonshinerd/trokim/issues/88) | Agente de documento (extração, qualidade e abstenção) | @gabrielcrzojo | 1 | Contrato do épico; **não-bloqueante** | 4 h |
| [#89](https://github.com/moonshinerd/trokim/issues/89) | Validação dos campos extraídos e conciliação | @rebecaboncaputo | 1 | **Não-bloqueante** | 3 h |
| [#90](https://github.com/moonshinerd/trokim/issues/90) | Dataset multimodal sintético e gabarito de campos | @rebecaboncaputo | 1 | **Não-bloqueante** | 4 h |
| [#91](https://github.com/moonshinerd/trokim/issues/91) | Mobile: captura e revisão dos campos | @Luix3005 | 1 | Contrato do épico; **não-bloqueante** | 4 h |
| [#92](https://github.com/moonshinerd/trokim/issues/92) | PicPay e Mercado Pago (reais) e Inter, C6 e Itaú (experimentais) | @moonshinerd | 1 | **Não-bloqueante** | 4,5 h |
| [#93](https://github.com/moonshinerd/trokim/issues/93) | Tutoriais por banco e tela de bancos suportados | @zainoca, @Luix3005 | 1 | Lista de bancos da [#92](https://github.com/moonshinerd/trokim/issues/92) | 3 h |
| [#94](https://github.com/moonshinerd/trokim/issues/94) | Consultas determinísticas sobre os dados do usuário | @rebecaboncaputo | 1 | **Não-bloqueante** | 4 h |
| [#95](https://github.com/moonshinerd/trokim/issues/95) | Chat com contas, parcelas e dívidas | @gabrielcrzojo, @moonshinerd | 2 | **Bloqueada por [#94](https://github.com/moonshinerd/trokim/issues/94)** | 4 h |
| [#96](https://github.com/moonshinerd/trokim/issues/96) | Endpoint de documentos, orquestração e importação | @moonshinerd, @gabrielcrzojo | 2 | **Bloqueada por [#87](https://github.com/moonshinerd/trokim/issues/87), [#88](https://github.com/moonshinerd/trokim/issues/88) e [#89](https://github.com/moonshinerd/trokim/issues/89)** | 3 h |
| [#97](https://github.com/moonshinerd/trokim/issues/97) | Mobile: chat com contexto e documento ponta a ponta | @Luix3005, @zainoca | 2 | **Bloqueada por [#91](https://github.com/moonshinerd/trokim/issues/91), [#95](https://github.com/moonshinerd/trokim/issues/95) e [#96](https://github.com/moonshinerd/trokim/issues/96)** | 4 h |
| [#98](https://github.com/moonshinerd/trokim/issues/98) | Benchmark multimodal e do chat com os dados do usuário | @rebecaboncaputo, @gabrielcrzojo | 2 | **Bloqueada por [#90](https://github.com/moonshinerd/trokim/issues/90), [#95](https://github.com/moonshinerd/trokim/issues/95) e [#96](https://github.com/moonshinerd/trokim/issues/96)** | 4 h |
| [#99](https://github.com/moonshinerd/trokim/issues/99) | Docs, ADRs, resultados e documento da Entrega 5 | @moonshinerd, @zainoca | 2 | **Bloqueada por [#97](https://github.com/moonshinerd/trokim/issues/97) e [#98](https://github.com/moonshinerd/trokim/issues/98)** | 4 h |
| [#100](https://github.com/moonshinerd/trokim/issues/100) | Homologação em aparelho real e congelamento | todos | 3 | Depende da Fase 2 | 3 h |

**Revisão cruzada** (1 aprovação de outro membro por PR): [#87](https://github.com/moonshinerd/trokim/issues/87) por @gabrielcrzojo, [#88](https://github.com/moonshinerd/trokim/issues/88) por @moonshinerd, [#89](https://github.com/moonshinerd/trokim/issues/89) por @zainoca, [#90](https://github.com/moonshinerd/trokim/issues/90) por @gabrielcrzojo, [#91](https://github.com/moonshinerd/trokim/issues/91) por @zainoca, [#92](https://github.com/moonshinerd/trokim/issues/92) por @Luix3005, [#93](https://github.com/moonshinerd/trokim/issues/93) por @moonshinerd e [#94](https://github.com/moonshinerd/trokim/issues/94) por @gabrielcrzojo.

### 7.3 MkDocs sempre atualizado

Cada issue exige a atualização do MkDocs **no mesmo PR** (regra do `AGENTS.md`). Para não haver conflito, cada uma edita só as suas páginas:

| Issue | Páginas do MkDocs que ela atualiza |
|:---:|---|
| [#87](https://github.com/moonshinerd/trokim/issues/87) | ADR 0021 (nova), [Mapa do Sistema](arquitetura/mapa-do-sistema.md), [Guia de Uso](guia-de-uso.md) (variáveis `OCR_PROVIDER` e `VISION_*`), [Requisitos](requisitos.md) (RNF12) |
| [#88](https://github.com/moonshinerd/trokim/issues/88) | [Agentes](agentes/index.md), `agentes/document-agent.md` (nova), [Mapa do Sistema](arquitetura/mapa-do-sistema.md), [ADR 0016](adr/0016-arquitetura-multiagente.md) (nota) |
| [#89](https://github.com/moonshinerd/trokim/issues/89) | [Validation Agent](agentes/validation-agent.md) (códigos novos) |
| [#90](https://github.com/moonshinerd/trokim/issues/90) | `pesquisa/gabarito-multimodal.md` (nova), [Gabarito Multiagente](pesquisa/gabarito-multiagente.md), [ADR 0008](adr/0008-material-comparativo-versionado.md) (nota) |
| [#91](https://github.com/moonshinerd/trokim/issues/91) | [Guia de Uso](guia-de-uso.md) (importar por foto), `mobile/README.md`, [Protótipo](prototipo.md) |
| [#92](https://github.com/moonshinerd/trokim/issues/92) | ADR 0022 (nova), [Categorias](arquitetura/categorias.md), [Guia de Uso](guia-de-uso.md) (bancos suportados), [Requisitos](requisitos.md) (RF29), [ADR 0017](adr/0017-perfis-de-banco-e-natureza-do-lancamento.md) (nota) |
| [#93](https://github.com/moonshinerd/trokim/issues/93) | [Guia de Uso](guia-de-uso.md) (tutorial por banco), [Protótipo](prototipo.md), `mobile/README.md` |
| [#94](https://github.com/moonshinerd/trokim/issues/94) | [Analysis Agent](agentes/analysis-agent.md), [ADR 0004](adr/0004-calculos-deterministicos.md) (nota) |
| [#95](https://github.com/moonshinerd/trokim/issues/95) | [Analysis](agentes/analysis-agent.md), [Communication](agentes/communication-agent.md) e [Validation](agentes/validation-agent.md), [Orquestrador](agentes/orquestrador.md), ADR 0023 (nova), [Requisitos](requisitos.md) (RF30) |
| [#96](https://github.com/moonshinerd/trokim/issues/96) | `agentes/document-agent.md`, [Agentes](agentes/index.md), [Guia de Uso](guia-de-uso.md) (API), [Arquitetura](arquitetura/index.md), [Requisitos](requisitos.md) (RF27 e RF28) |
| [#97](https://github.com/moonshinerd/trokim/issues/97) | [Guia de Uso](guia-de-uso.md) (chat com contas e importação por foto), `mobile/README.md`, [Protótipo](prototipo.md) |
| [#98](https://github.com/moonshinerd/trokim/issues/98) | [Histórico de Resultados](pesquisa/resultados.md) (nova execução e gráficos), `pesquisa/gabarito-multimodal.md`, [Gabarito Multiagente](pesquisa/gabarito-multiagente.md) |
| [#99](https://github.com/moonshinerd/trokim/issues/99) | **Varredura final de todo o MkDocs**: ADRs 0021 a 0023 aceitas, requisitos, planejamento, glossário, apresentação e atas |
| [#100](https://github.com/moonshinerd/trokim/issues/100) | [Planejamento](planejamento.md) (homologação e pendências) |

**Revisão do MkDocs do início da semana** (regra do `AGENTS.md`): o MkDocs foi conferido contra o código; os números de testes da API (418) batem com a execução, os links internos estão sem quebra e o `make docs-build` passa. A lacuna encontrada foi a referência dos endpoints, que não listava as rotas de contas, arquivos, parcelas, transferências, regras de categoria e cenários; ela entrou no [Guia de Uso](guia-de-uso.md). Não foi possível reexecutar os testes de pesquisa e do app Flutter neste ambiente, então esses dois números seguem como informados na Entrega 4. As issues da semana foram abertas **antes** desta revisão, o que contraria a ordem do `AGENTS.md`, e o desvio fica registrado aqui.

**Persistência e backup (já em `main` antes da Fase 1):** a biblioteca do usuário passou a ser gravada no SQLite local e restaurada ao iniciar a API, com backup criptografado `.trokim` ([#102](https://github.com/moonshinerd/trokim/issues/102), [ADR 0024](adr/0024-persistencia-local-e-backup-criptografado.md)). Por isso as issues da semana já nascem sobre dados duráveis. As telas de backup já estão em Ajustes; o armazenamento no aparelho e a API sem estado foram incorporados na #104, conforme a ADR 0025.

**Backend em contêiner (já em `main`):** `deploy/Dockerfile` e o `docker-compose.yml` sobem só a API com o OCR local e os embeddings já baixados, como usuário sem privilégios, com os dados em volume ([ADR 0021](adr/0021-visao-e-ocr-modulares.md), [#87](https://github.com/moonshinerd/trokim/issues/87)). O app Flutter segue instalado no aparelho.

**Armazenamento no aparelho e API sem estado (já em `main`):** o aparelho guarda a biblioteca cifrada e a API a mantém só em memória ([ADR 0025](adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md), [#104](https://github.com/moonshinerd/trokim/issues/104)).

**Encaminhado para a Semana 6 e herdado pela Semana 7:** as pendências herdadas da Semana 4 — redação com paráfrase verificada, política de escopo para previsão de preço (C27) e revisão humana dos casos sinalizados ([#105](https://github.com/moonshinerd/trokim/issues/105)) — passaram a integrar a milestone da Semana 7.

### Revisão da captura de documentos (#91)

A PR #110 implementou o fluxo inicial com repositório falso e revisão humana. A revisão
acrescentou validação única para o formulário e a confirmação, tratamento de
respostas após fechar a tela, acesso pelo fluxo de importação e testes de
regressão. A extração e a confirmação reais na API foram concluídas depois na
integração [#97](https://github.com/moonshinerd/trokim/issues/97) (seção 7.4).

A integração da PR #110 com o catálogo de bancos da `main` preserva os sete
bancos, seus tutoriais e o pedido de suporte, junto ao acesso à revisão de
documentos. Os testes de bancos suportados verificam a coexistência dessas
entradas. A configuração de backup continua recebendo o cliente e os seletores
fornecidos pela tela de Ajustes.

Na #96, a consulta local do estabelecimento cita os documentos confirmados. A #94 fornece as consultas determinísticas; a #95 integra conta, período, parcelas e dívidas ao chat, com filtros e contexto agregado.

### 7.4 Fechamento da semana (27/11)

As issues da Fase 2 que faltavam entraram num único PR (`feature/entrega-5-semana-5`): a #95
(chat com contas, parcelas e dívidas, trazida do PR #119), a #97 (chat com contexto e
documento ligados ao endpoint real no app), a #98 (benchmark), a #99 (esta varredura) e a #117
(origem manual e conciliação com o extrato).

| Frente | O que entrou | Onde |
|---|---|---|
| Documento por foto ou PDF | Escolha do motor por requisição (`GET /v1/documents/engines`, `engine`, `allow_remote`), visão com CPF, CNPJ, agência e conta tarjados, instrução explícita para a VLM | [ADR 0021](adr/0021-visao-e-ocr-modulares.md), [Agente de documento](agentes/document-agent.md) |
| Confirmação | Origem `manual` para o que o usuário digitou; extrato importado depois concilia o comprovante do mesmo Pix | [ADR 0026](adr/0026-confirmacao-e-consulta-de-documentos.md) |
| Chat com os dados | Validador de números sem falso positivo para ano do rótulo, numeração de lista e subtração | [Histórico de resultados, 11.5](pesquisa/resultados.md#115-defeito-achado-pelo-benchmark-falsos-positivos-do-validador) |
| App | Seletor de conta e período, cards de cálculo, perguntas sugeridas, estado vazio, documento no endpoint real e consentimento para visão remota | [Guia de Uso](guia-de-uso.md), [Protótipo](prototipo.md) |
| Benchmark | OCR x VLM local x VLM remota nos 40 documentos e 20 cenários do chat | [Histórico de resultados, seção 11](pesquisa/resultados.md#11-semana-5-motores-de-leitura-e-chat-com-os-dados-do-usuario), [Gabarito do chat](pesquisa/gabarito-chat-dados.md) |

**Hipóteses:** (1) acerto por campo de 90% **não** atingido no critério exato (82,5% e 77,2%;
todos os erros são espaço ou acento em nomes, os números acertam 100%); (2) abstenção em 100%
dos ilegíveis **sustentada**; (3) a VLM **não** melhorou a leitura neste corpus, porque o agente
só a consulta quando falta campo; (4) o chat calcula 32 de 32 valores certos e entrega 27 de 32
com o Qwen de 1,5 B, sem número inventado na resposta final.

**Pendências assumidas:** a homologação em aparelho Android **físico** (a [#100](https://github.com/moonshinerd/trokim/issues/100)
foi feita no Chrome emulando um Pixel 7, seção 7.5); revisão humana cega dos resultados; repetição
das execuções; a VLM como corretora de nomes (hoje só complementa campo ausente) e as faturas em
que a VLM repete a chave `amount`; datas no formato brasileiro ainda retidas pelo validador.

### 7.5 Homologação da Entrega 5 (#100)

**Data:** 27/11/2026. **Ambiente:** o app compilado como Flutter Web e aberto no Chrome emulando
um Pixel 7 (412 × 915 px, toque, agente de usuário do Android 14, `pt-BR`), com a API local na
porta 8010, banco SQLite temporário, OCR local (RapidOCR), `ollama/qwen2.5:1.5b` no chat e,
na etapa de visão, `openrouter/google/gemini-2.5-flash-lite` como modelo remoto. Só arquivos de
`research/synthetic_data/`.

**O que difere de um aparelho de verdade.** O navegador não tem câmera (a foto entra por
**Escolher imagem**) nem o armazenamento criptografado do aparelho: a compilação web usa a
biblioteca em memória (`mobile/homologacao/main_web.dart`), porque o `path_provider` não tem
implementação web. Isso não muda as telas nem as chamadas à API. A equipe aceitou a emulação
como homologação desta entrega; instalar o APK num aparelho físico fica como pendência.

**Como repetir:** `mobile/homologacao/preparar_web.sh` compila e serve o app; depois,
`uv run --project api --with playwright python mobile/homologacao/roteiro_web.py <pasta>`
toca cada botão e salva um print por passo (`--visao` inclui a etapa remota, com a chave em
`OPENROUTER_API_KEY`). O roteiro rodou inteiro duas vezes, sem falha.

| # | Passo | Resultado |
|:---:|---|---|
| 1 | Foto legível `D02.png` (Pix) com OCR local | Banco, valor (546,40), data e favorecido lidos com confiança alta, em 5,9 a 12,9 s. O nome sai colado (`PessoaExemploAlfa`) e é corrigido na revisão antes de **Confirmar** |
| 2 | Foto ilegível `D32.png` | Nenhum campo, pedido de nova foto, nada criado; o porteiro de qualidade decide em 89 ms |
| 3 | PDF de fatura `D05.pdf` | Banco, vencimento, total e três linhas em 8,3 s; a data de emissão vazia bloqueia **Confirmar** até ser preenchida |
| 4 | Importar `fatura_nubank_aberta_pessoal.ofx` | O app pergunta o dono (pessoal ou Empresas) e se a fatura ainda está aberta; entra como conta pessoal |
| 5 | Chat: "Quanto gastei na Pessoa Exemplo Alfa?" | R$ 546,40, o lançamento e "Lido de foto ou PDF, confirmado por você" |
| 6 | Chat: "Quais parcelas ainda tenho a pagar?" | R$ 1.351,24 em 3 parcelamentos, R$ 426,41 por mês, até 2027-03 |
| 7 | Chat com **Fatura aberta** no seletor: "Quanto gastei?" | O card mostra R$ 527,65 (calculado por código), mas o texto do Qwen de 1,5 B foi retido pelo validador nas duas execuções |
| 8 | Tutorial do PicPay | Marcado como **Experimental**, com fatura do cartão e extrato da conta |
| 9 | Chat geral sem dados importados: reserva de emergência, auditoria e um poema (fora do escopo) | Resposta fundamentada com fontes da CVM e do BCB; abstenção no poema, com perguntas rápidas |
| 10 | API desligada e religada | Erro amigável com **Tentar novamente**; a nova tentativa responde sem duplicar a pergunta |
| 11 | Visão remota em Ajustes | O app pede consentimento antes de qualquer envio; com ele salvo, a fatura `D12.jpg` foi lida em 7,4 a 8,3 s |
| 12 | Sem internet (rede externa bloqueada no processo da API) | O OCR local leu `D02.png` como no passo 1 |

**Defeitos achados e corrigidos neste PR:**

- **Chat geral bloqueado sem dados.** Com a biblioteca vazia, o chat respondia "importe um
  extrato" a qualquer pergunta, até a "como montar uma reserva de emergência?", e o RAG da
  Semana 3 ficava fora do alcance de quem acabou de instalar o app. Agora só pergunta sobre os
  próprios lançamentos leva à importação (`asksAboutOwnData`, em `chat_controller.dart`).
- **Sugestão de um mês sem dados.** A fatura aberta vai até o fechamento (03/12), mas só tem
  lançamentos até a exportação (14/11). O chat sugeria "Gastos de dez/2026", que respondia
  "não há dados". A sugestão e o seletor de período passam a usar o último dia com lançamento
  (`covered_until`).
- **Selo "OFX" em documento.** O lançamento confirmado de uma foto aparecia em Extratos com o
  selo **OFX**; agora mostra **Documento** (ou **Manual**, quando digitado).
- **Rede na abertura da API.** Ao ser importado, o LiteLLM baixava do GitHub a tabela de preços
  dos modelos e, sem internet, tentava três vezes antes de desistir. A API passa a usar a cópia
  local (`api/app/__init__.py`), e um teste garante que importar a API não abre conexão externa.
- **Roteiro da demonstração.** O tutorial do PicPay fica em **Extratos → Importar extrato**, não
  em Ajustes; corrigido em [Apresentação](apresentacao.md).

**Bugs conhecidos (não quebram a demonstração; ficam como limitação):**

- Com **Fatura aberta** no seletor, o texto da resposta a "Quanto gastei?" foi retido pelo
  validador; o número aparece no card de cálculo. A pergunta sugerida para esse recorte ("Qual
  o total da fatura aberta?") e o roteiro da demonstração não passam por esse caso.
- Na fatura `D12.jpg` com a visão remota, total e data ficaram vazios e a contribuição da visão
  foi descartada (a falha de formato já registrada no benchmark, seção 11 do Histórico de
  resultados); a revisão bloqueia **Confirmar** até o usuário preencher.
- A trilha da foto ilegível diz "confira os avisos antes de confirmar", embora não haja o que
  confirmar.
- O card de fonte "Biblioteca local" mostra "Relevância 0%", número que só faz sentido para
  trechos do RAG.

**Pendências:** APK num aparelho Android físico, com câmera de verdade; modo avião no aparelho
(aqui o bloqueio foi no processo da API); arquivos reais do PicPay e do Mercado Pago, que só o
dono da conta pode testar no próprio aparelho; ensaio da apresentação pela equipe.

**Repositório:** nenhuma chave nos arquivos versionados e só dados sintéticos; os prints usam
apenas `research/synthetic_data/`.

**Entrega:** tag `entrega-5`, no commit de merge deste PR na `main`.

| Revisão do OCR | Foto ilegível | PDF de fatura | Extratos |
|:---:|:---:|:---:|:---:|
| ![Revisão do OCR](assets/homologacao/semana-5/03-revisao-ocr.webp){ width="180" } | ![Foto ilegível](assets/homologacao/semana-5/06-ilegivel.webp){ width="180" } | ![PDF de fatura](assets/homologacao/semana-5/07-pdf-fatura.webp){ width="180" } | ![Extratos](assets/homologacao/semana-5/09b-extratos-lista.webp){ width="180" } |
| **Chat com o documento** | **Parcelas** | **Banco experimental** | **Consentimento** |
| ![Chat com o documento](assets/homologacao/semana-5/12-chat-documento.webp){ width="180" } | ![Parcelas](assets/homologacao/semana-5/13-chat-parcelas.webp){ width="180" } | ![Tutorial do PicPay](assets/homologacao/semana-5/15-tutorial-picpay.webp){ width="180" } | ![Consentimento](assets/homologacao/semana-5/27-dialogo-consentimento.webp){ width="180" } |

Os 26 prints estão em `docs/assets/homologacao/semana-5/`.

### Atualização de implementação da #95 — 25/11/2026

Integração implementada sobre a #94 e a #96: roteamento determinístico, filtros do endpoint,
esclarecimentos sem modelo, validação de números pessoais e prompt agregado. A
[ADR 0023](adr/0023-contexto-do-usuario-no-chat.md) registra o limite de privacidade.
As dependências na tabela acima descrevem a ordem planejada; a #94 já foi integrada.
A integração visual (#97), o benchmark ampliado (#98) e a homologação (#100) seguiram separados
(a homologação está na seção 7.5).

---

## 8. Semana 6 — Integração Completa (Concluída)

O entregável oficial da **Semana 6 (30/11 a 04/12)** é a *aplicação funcional ponta a ponta*
(Flutter + FastAPI + RAG + Banco Vetorial + Multiagente + Multimodal). A integração completa foi
consolidada em `main` ao longo do fechamento da Semana 5 (PRs #121, #122 e #123) e encerrada na
milestone **"Semana 6 — Integração Completa"** com o fechamento da issue
[#104](https://github.com/moonshinerd/trokim/issues/104) (armazenamento cifrado no aparelho e API
sem estado, [ADR 0025](adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md)).

### Checklist de Cobertura da Entrega 6

- [x] **Aplicação integrada ponta a ponta:** aplicativo Flutter conectado à API FastAPI com importação multi-conta (OFX, PDF e CSV), captura e revisão documental (OCR local e visão opcional), chat multiagente com contexto de contas e dívidas, busca híbrida no SQLite-Vec e histórico de conversas.
- [x] **Armazenamento cifrado no aparelho ([#104](https://github.com/moonshinerd/trokim/issues/104)):** biblioteca financeira cifrada com AES-256-GCM e chave no armazenamento seguro do sistema, restaurada à API ao abrir o app ([ADR 0025](adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md)), somada ao backup `.trokim` cifrado por senha ([ADR 0024](adr/0024-persistencia-local-e-backup-criptografado.md)).
- [x] **CI verde nos quatro jobs na `main`:** `api` (825 passados, 4 pulados), `research` (271 passados, 1 pulado), `mobile` (319 passados; na Semana 7, 866, 283 e 339) e `docs` (`make docs-build --strict`).

As pendências de pesquisa herdadas da Semana 4 ([#105](https://github.com/moonshinerd/trokim/issues/105))
e a homologação em aparelho Android físico passaram para a Semana 7.

---

## 9. Semana 7 — Testes e Refinamento (Entrega Final)

O entregável oficial da **Semana 7 (07/12 a 11/12)** é **Testes e refinamento: relatório final +
apresentação**. O objetivo é deixar o **Trokim** pronto para uso real sem publicação em loja (APK
de release + API com subida simples + modo demonstração), validar ponta a ponta, auditar segurança
e LGPD e consolidar o relatório final e a apresentação com evidências reproduzíveis.

Todas as tarefas estão na milestone **"Semana 7 — Testes e Refinamento (Entrega Final)"**, sob o
épico [#125](https://github.com/moonshinerd/trokim/issues/125), conduzido por **@moonshinerd** e
**@gabrielcrzojo**. A equipe planejou deixar o código e os documentos prontos na **sexta-feira,
04/12/2026**, mantendo a janela oficial até **11/12/2026** como margem para ensaio e conferência da
apresentação final.

### 9.1 Cronograma

| Quando | O que | Issues |
|---|---|---|
| **Fase 1 (paralelo)** | Testes ponta a ponta, segurança/LGPD, cenários, infraestrutura/API, homologação Android real, avaliação final, onboarding, modo demonstração e pendência herdada | [#126](https://github.com/moonshinerd/trokim/issues/126), [#127](https://github.com/moonshinerd/trokim/issues/127), [#128](https://github.com/moonshinerd/trokim/issues/128), [#129](https://github.com/moonshinerd/trokim/issues/129), [#130](https://github.com/moonshinerd/trokim/issues/130), [#131](https://github.com/moonshinerd/trokim/issues/131), [#132](https://github.com/moonshinerd/trokim/issues/132), [#133](https://github.com/moonshinerd/trokim/issues/133), [#105](https://github.com/moonshinerd/trokim/issues/105) |
| **Fase 2 (bloqueadas)** | Relatório final, apresentação com plano B, revisão geral do MkDocs, congelamento e release `v1.0.0` | [#134](https://github.com/moonshinerd/trokim/issues/134), [#135](https://github.com/moonshinerd/trokim/issues/135), [#136](https://github.com/moonshinerd/trokim/issues/136), [#137](https://github.com/moonshinerd/trokim/issues/137) |
| **07/12 a 11/12** | Margem de segurança: ensaio da apresentação, conferência do plano B offline e entrega final | — |

```mermaid
flowchart TD
    subgraph "Fase 1: entregas independentes em paralelo"
        S126["#126 Suíte ponta a ponta e desempenho<br/><b>@moonshinerd</b>"]
        S127["#127 Android real, polimento e APK<br/><b>@gabrielcrzojo</b>"]
        S128["#128 Avaliação final consolidada<br/><b>@gabrielcrzojo</b>"]
        S129["#129 Segurança, LGPD e matriz de riscos<br/><b>@moonshinerd</b>"]
        S130["#130 Simulação de cenários (RF08)<br/><b>@moonshinerd</b>"]
        S131["#131 Onboarding, conexão e estado offline<br/><b>@gabrielcrzojo</b>"]
        S132["#132 Subida com make up, health e modo degradado<br/><b>@moonshinerd</b>"]
        S133["#133 Modo demonstração e instalação sem loja<br/><b>@gabrielcrzojo</b>"]
        S105["#105 Paráfrase, C27 e revisão humana (herdada)<br/><b>@gabrielcrzojo</b>"]
    end
    subgraph "Fase 2: consolidação e release (bloqueadas)"
        S134["#134 Relatório final<br/><b>@moonshinerd + @gabrielcrzojo</b>"]
        S135["#135 Apresentação final e plano B<br/><b>@gabrielcrzojo</b>"]
        S136["#136 Revisão geral do MkDocs e README<br/><b>@moonshinerd</b>"]
        S137["#137 Congelamento, clone limpo e release v1.0.0<br/><b>@moonshinerd + @gabrielcrzojo</b>"]
    end
    S126 -->|bloqueia| S134
    S126 -->|bloqueia| S136
    S128 -->|bloqueia| S134
    S128 -->|bloqueia| S135
    S129 -->|bloqueia| S134
    S129 -->|bloqueia| S137
    S130 -->|bloqueia| S136
    S131 -->|bloqueia| S136
    S132 -->|bloqueia| S134
    S132 -->|bloqueia| S136
    S133 -->|bloqueia| S135
    S133 -->|bloqueia| S136
    S127 -->|bloqueia| S135
    S127 -->|bloqueia| S137
    S134 -->|bloqueia| S137
    S135 -->|bloqueia| S137
    S136 -->|bloqueia| S137
```

### 9.2 Matriz de tarefas e responsabilidades

| Issue | Escopo | Responsável | Fase | Precedência |
|:---:|---|:---:|:---:|---|
| [#126](https://github.com/moonshinerd/trokim/issues/126) | API: suíte ponta a ponta, casos de borda e medição de desempenho do fluxo completo | @moonshinerd | 1 | **Não-bloqueante** |
| [#127](https://github.com/moonshinerd/trokim/issues/127) | Mobile: homologação em aparelho Android real, polimento de telas e APK de release | @gabrielcrzojo | 1 | **Não-bloqueante** |
| [#128](https://github.com/moonshinerd/trokim/issues/128) | Research: avaliação final consolidada (tabela única de métricas × metas, execuções e gráficos) | @gabrielcrzojo | 1 | **Não-bloqueante** |
| [#129](https://github.com/moonshinerd/trokim/issues/129) | Chore: revisão de segurança, privacidade (LGPD), dependências e matriz de riscos final | @moonshinerd | 1 | **Não-bloqueante** |
| [#130](https://github.com/moonshinerd/trokim/issues/130) | API e mobile: simulação e comparação de cenários orçamentários (RF08) ponta a ponta | @moonshinerd | 1 | **Não-bloqueante** |
| [#131](https://github.com/moonshinerd/trokim/issues/131) | Mobile: onboarding de primeira abertura, teste de conexão com a API e estado offline | @gabrielcrzojo | 1 | **Não-bloqueante** |
| [#132](https://github.com/moonshinerd/trokim/issues/132) | API: subida com um comando (`make up`), health detalhado e modo degradado sem LLM | @moonshinerd | 1 | **Não-bloqueante** |
| [#133](https://github.com/moonshinerd/trokim/issues/133) | [Modo demonstração e guia de instalação](instalacao.md), com [homologação por pessoa de fora não executada](instalacao-validacao.md) (limitação aceita) | @gabrielcrzojo | 1 | **Não-bloqueante** |
| [#105](https://github.com/moonshinerd/trokim/issues/105) | Research (herdada): paráfrase verificada, recusa de previsão de preço e revisão humana | @gabrielcrzojo | 1 | **Não-bloqueante** (P2) |
| [#134](https://github.com/moonshinerd/trokim/issues/134) | Docs: relatório final (problema, decisões, resultados, riscos e limitações) | @moonshinerd, @gabrielcrzojo | 2 | **Bloqueada por [#126](https://github.com/moonshinerd/trokim/issues/126), [#128](https://github.com/moonshinerd/trokim/issues/128), [#129](https://github.com/moonshinerd/trokim/issues/129) e [#132](https://github.com/moonshinerd/trokim/issues/132)** |
| [#135](https://github.com/moonshinerd/trokim/issues/135) | Docs: apresentação final, roteiro, demonstração com duas modalidades e plano B | @gabrielcrzojo | 2 | **Bloqueada por [#127](https://github.com/moonshinerd/trokim/issues/127), [#128](https://github.com/moonshinerd/trokim/issues/128) e [#133](https://github.com/moonshinerd/trokim/issues/133)** |
| [#136](https://github.com/moonshinerd/trokim/issues/136) | Docs: revisão geral do MkDocs, requisitos, planejamento e README contra o código final | @moonshinerd | 2 | **Bloqueada por [#126](https://github.com/moonshinerd/trokim/issues/126), [#130](https://github.com/moonshinerd/trokim/issues/130), [#131](https://github.com/moonshinerd/trokim/issues/131), [#132](https://github.com/moonshinerd/trokim/issues/132) e [#133](https://github.com/moonshinerd/trokim/issues/133)** |
| [#137](https://github.com/moonshinerd/trokim/issues/137) | Chore: congelamento, clone limpo e release `v1.0.0` | @moonshinerd, @gabrielcrzojo | 2 | **Bloqueada por todas as demais da Semana 7** |

**Estado em 04/12/2026 (entrega do PR #139).** Entregues: #127 (homologação em Galaxy `SM-S721B` com o APK de
release, registro em [`mobile/VALIDACAO_ENTREGA_FINAL.md`](https://github.com/moonshinerd/trokim/blob/main/mobile/VALIDACAO_ENTREGA_FINAL.md);
ficam sem cobertura no aparelho a foto da câmera, o modo avião e os extratos reais de PicPay e
Mercado Pago), #128 (três execuções e a [tabela final](pesquisa/resultados.md#12-semana-7-avaliacao-final-consolidada),
com duas metas de acerto por campo **não atingidas**), #131 (primeira abertura, teste de conexão por
componente e banner, [RF33](requisitos.md)) e #133 (modo demonstração, [RF35](requisitos.md)).
Suítes verdes juntas: 866 testes na API, 285 em pesquisa e 341 no app.

**#134 e #136 (04/12/2026).** Relatório final em [`relatorio-final.md`](relatorio-final.md) e revisão geral do MkDocs contra o código: RF33 a RF35 e a rastreabilidade de RNF03 a RNF05 (sem teste automatizado, dito na tabela), contagens de testes atuais (API 866, pesquisa 285, app 341), README e índice com o estado final. Seguem abertas a #135 (apresentação), a #137 (congelamento e release) e a #105.

**#132 (fechada em 04/12/2026).** `make up` validado em clone limpo com o Docker: a API sobe em `:8000` com os seis componentes do `/health` informando o estado. A validação achou um defeito: o índice vetorial não era gerado no contêiner (`vector_store` indisponível); o `deploy/entrypoint.sh` agora o gera na primeira subida.

**#137 (07/12/2026).** Congelamento e release [`v1.0.0`](https://github.com/moonshinerd/trokim/releases/tag/v1.0.0). Clone limpo do GitHub (commit `9d58ada`) num diretório novo, seguindo só o README: `make build` (que roda o `make setup`), `make test` (API 890 passados e 3 pulados; pesquisa 293 e 1), `make docs-build`, `flutter test` (341) e `make up` verdes. O `/health` respondeu `healthy`, com `api`, `database`, `vector_store` e `ocr` em `ok`, `language_model` indisponível (sem Ollama) e `vision` desligada. O `make lint` falhou em três avisos `info` do `flutter analyze`, que o CI não trata como erro (`--no-fatal-infos`) e o Makefile trata: corrigidos neste PR, o lint passa nos dois. A release traz o APK, o relatório final em PDF e o vídeo de reserva da [apresentação](roteiro-apresentacao.md#registro-dos-ensaios-e-da-release), gravado com `roteiro_web.py --video`. O que não coube nas sete semanas ficou como limitação aceita e documentada no [relatório final](relatorio-final.md) e em [Segurança, privacidade e riscos](seguranca-e-riscos.md), sem issue aberta. Os dois ensaios cronometrados da apresentação seguem com a equipe.

**Fechamento (12/12/2026).** Todas as issues da milestone estão fechadas e não há PR aberto. Depois do clone limpo só mudou documentação, então os números do clone limpo continuam valendo. A apresentação final e os dois ensaios cronometrados ainda não aconteceram: a [tabela de ensaios](roteiro-apresentacao.md#registro-dos-ensaios-e-da-release) fica para ser preenchida depois deles. A homologação da instalação por uma pessoa de fora do projeto não foi executada e ficou como limitação aceita ([registro](instalacao-validacao.md)).

**Revisão final da documentação (12/12/2026).** Varredura de todo o MkDocs e dos READMEs contra o código: as 37 rotas da API, os caminhos de código citados, os links para arquivos do repositório, os alvos do `make`, a rastreabilidade dos 47 requisitos e as versões da stack. Saíram restos de extração de PDF e o nome antigo do projeto nas Guiding Questions, a contagem de GQs (13), a pasta do chat no RF13, a contradição sobre persistência na ADR 0015 e a árvore do app no `mobile/README.md`; a página de homologação entrou na navegação. O código passou a ter a licença MIT. A versão declarada da API (`0.1.0` em `api/pyproject.toml` e no Swagger) não acompanha a do app (`1.0.0`) e ficou assim para não mudar código depois da tag.

**Correções da apresentação e atualização da release (12/12/2026).** A montagem da apresentação de 15 minutos achou divergências, corrigidas aqui: o `baseline.json` era uma cópia do resultado com política e voltou ao controle sem política ([resultados, seção 5](pesquisa/resultados.md#5-benchmark-de-recuperacao-semana-2)), com o teste dos snapshots conferindo a política; a revisão humana da #105 (feita) e a das três rodadas finais (pendente) apareciam como uma só; e o relatório usava 50 ms como meta de latência, mas o RNF04 define 100 ms. O [roteiro](roteiro-apresentacao.md) passou de 7 para 15 minutos e a página da [apresentação](apresentacao.md#por-que-estas-metricas) ganhou o motivo de cada métrica. A pedido da equipe, a tag `v1.0.0` passou a incluir estas correções e a licença MIT. Entre o APK publicado em 07/12 e esta versão não mudou código da API nem do app, então o APK e o vídeo são os mesmos.

### 9.3 MkDocs sempre atualizado

Mantendo a regra do `AGENTS.md`, cada entrega da Semana 7 atualiza suas páginas no mesmo PR:

| Issue | Páginas do MkDocs que ela atualiza |
|:---:|---|
| [#126](https://github.com/moonshinerd/trokim/issues/126) | [Histórico de Resultados](pesquisa/resultados.md) (desempenho ponta a ponta), [Requisitos](requisitos.md) |
| [#127](https://github.com/moonshinerd/trokim/issues/127) | [Planejamento](planejamento.md) (homologação em aparelho físico), `mobile/README.md` |
| [#128](https://github.com/moonshinerd/trokim/issues/128) | [Histórico de Resultados](pesquisa/resultados.md) (tabela consolidada e gráficos) |
| [#129](https://github.com/moonshinerd/trokim/issues/129) | [Segurança, Privacidade e Riscos](seguranca-e-riscos.md) (nova), [Matrizes de Risco](pesquisa/matrizes.md) |
| [#130](https://github.com/moonshinerd/trokim/issues/130) | [Requisitos](requisitos.md), [Guia de Uso](guia-de-uso.md), nova ADR |
| [#131](https://github.com/moonshinerd/trokim/issues/131) | [Guia de Uso](guia-de-uso.md), [Protótipo](prototipo.md) |
| [#132](https://github.com/moonshinerd/trokim/issues/132) | [Guia de Uso](guia-de-uso.md), [Mapa do Sistema](arquitetura/mapa-do-sistema.md), [Communication Agent](agentes/communication-agent.md), nova ADR |
| [#133](https://github.com/moonshinerd/trokim/issues/133) | [Guia de Uso](guia-de-uso.md), [Apresentação](apresentacao.md) |
| [#134](https://github.com/moonshinerd/trokim/issues/134) | Relatório final no MkDocs |
| [#135](https://github.com/moonshinerd/trokim/issues/135) | [Apresentação](apresentacao.md) (roteiro final e plano B) |
| [#136](https://github.com/moonshinerd/trokim/issues/136) | **Varredura final de todo o MkDocs:** [Requisitos](requisitos.md), [Planejamento](planejamento.md), [Início](index.md), [Apresentação](apresentacao.md), [Guia de Uso](guia-de-uso.md) e `README.md` |
| [#137](https://github.com/moonshinerd/trokim/issues/137) | Conferência final em clone limpo e tag `v1.0.0` |
