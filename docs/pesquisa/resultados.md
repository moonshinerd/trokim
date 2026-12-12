# Histórico de resultados e gráficos

Esta página reúne **todas as execuções registradas** do benchmark da comparação LLM x RAG
(Semana 3), das execuções com o sistema multiagente (Semana 4, [seções 8 e 9](#8-semana-4-multiagente-nos-30-casos-da-comparacao)) e do
benchmark de recuperação (Semana 2) e da calibração visual sintética de documentos
(Semana 5, seções 10 e 11), com os gráficos de cada uma. Nenhuma
execução é sobrescrita: se os resultados melhorarem, a nova execução entra como uma nova
linha e uma nova pasta, e as antigas continuam acessíveis para comparação.

!!! note "Como os gráficos são gerados"
    Cada execução da comparação tem um `run.json` (data, commit, modelo, parâmetros e métricas) em
    `research/rag_benchmark/results/comparison/<id da execução>/`. O comando
    `make report-charts` lê esses arquivos e grava os gráficos em
    `docs/assets/comparacao/<id da execução>/`. Um teste (`research/test_run_registry.py`)
    falha se uma execução não tiver metadados, se os números do `run.json` não baterem com o
    relatório do runner, se faltar algum gráfico ou se esta página não citar a execução.
    Os registros de recuperação e de documentos ficam em `results/rag/` e `results/documents/`,
    respectivamente, no mesmo diretório de benchmarks.

## 1. Execuções registradas

| Execução | Data | Commit | Modelo e acesso | Casos | Respostas brutas | Revisão humana |
|---|---|---|---|:---:|---|---|
| [`2026-11-13-qwen2.5-1.5b`](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-11-13-qwen2.5-1.5b/run.json) | 13/11/2026 | `8bd00f2` | Qwen 2.5 de 1,5 B, cliente direto do Ollama | 30 | Não versionadas | Sim, [assistida por agente](https://github.com/moonshinerd/trokim/blob/main/artifacts/research/comparison_audit.md) |
| [`2026-11-16-qwen2.5-1.5b`](https://github.com/moonshinerd/trokim/tree/main/research/rag_benchmark/results/comparison/2026-11-16-qwen2.5-1.5b) | 16/11/2026 | `8b8b2e6` | Qwen 2.5 de 1,5 B, camada LiteLLM do app | 30 | [Sim](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-11-16-qwen2.5-1.5b/comparison_results.json) | Não |
| [`2026-11-18-qwen2.5-1.5b-multiagente-sem-teto`](https://github.com/moonshinerd/trokim/tree/main/research/rag_benchmark/results/comparison/2026-11-18-qwen2.5-1.5b-multiagente-sem-teto) | 18/11/2026 | `233566e` sem o teto de tokens | Qwen 2.5 de 1,5 B (Ollama), camada LiteLLM; **quatro abordagens**; achou o defeito do tempo limite (seção 8.1) | 30 + 20 cenários | [Sim](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-11-18-qwen2.5-1.5b-multiagente-sem-teto/comparison_results.json) | Não |
| [`2026-11-18-qwen2.5-1.5b-multiagente`](https://github.com/moonshinerd/trokim/tree/main/research/rag_benchmark/results/comparison/2026-11-18-qwen2.5-1.5b-multiagente) | 18/11/2026 | `233566e` | Qwen 2.5 de 1,5 B (Ollama), camada LiteLLM; **quatro abordagens** | 30 + 20 cenários | [Sim](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-11-18-qwen2.5-1.5b-multiagente/comparison_results.json) | Não (conferência automática dos sinalizados) |
| [`2026-11-18-gpt-6-luna-multiagente`](https://github.com/moonshinerd/trokim/tree/main/research/rag_benchmark/results/comparison/2026-11-18-gpt-6-luna-multiagente) | 18/11/2026 | `233566e` | GPT-6 Luna (OpenRouter), camada LiteLLM; **quatro abordagens** | 30 + 20 cenários | [Sim](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-11-18-gpt-6-luna-multiagente/comparison_results.json) | Não (conferência automática dos sinalizados) |
| [`2026-11-19-qwen2.5-1.5b-multiagente`](https://github.com/moonshinerd/trokim/tree/main/research/rag_benchmark/results/comparison/2026-11-19-qwen2.5-1.5b-multiagente) | 19/11/2026 | `5fa9517` (só documentação alterada) | Qwen 2.5 de 1,5 B (Ollama), camada LiteLLM; **quatro abordagens, protocolo do PR #85** | 30 + 20 cenários | [Sim](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-11-19-qwen2.5-1.5b-multiagente/comparison_results.json) | Pendente ([formulário](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-11-19-qwen2.5-1.5b-multiagente/audit_pending.json)) |
| [`2026-11-19-gpt-6-luna-multiagente`](https://github.com/moonshinerd/trokim/tree/main/research/rag_benchmark/results/comparison/2026-11-19-gpt-6-luna-multiagente) | 19/11/2026 | `5fa9517` (só documentação alterada) | GPT-6 Luna (OpenRouter), camada LiteLLM; **quatro abordagens, protocolo do PR #85** | 30 + 20 cenários | [Sim](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-11-19-gpt-6-luna-multiagente/comparison_results.json) | Pendente ([formulário](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-11-19-gpt-6-luna-multiagente/audit_pending.json)) |
| [`2026-12-04-qwen-105-r1`](https://github.com/moonshinerd/trokim/tree/main/research/rag_benchmark/results/comparison/2026-12-04-qwen-105-r1) | 04/12/2026 | `6831fd1` (alterada, #105) | Qwen 2.5 de 1,5 B (Ollama), camada LiteLLM; **quatro abordagens, rodada 1 da #105** | 30 + 20 cenários | [Sim](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-12-04-qwen-105-r1/comparison_results.json) | Pendente ([formulário](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-12-04-qwen-105-r1/audit_pending.json)) |
| [`2026-12-04-qwen-105-r2`](https://github.com/moonshinerd/trokim/tree/main/research/rag_benchmark/results/comparison/2026-12-04-qwen-105-r2) | 04/12/2026 | `6831fd1` (alterada, #105) | Qwen 2.5 de 1,5 B (Ollama), camada LiteLLM; **quatro abordagens, rodada 2 da #105** | 30 + 20 cenários | [Sim](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-12-04-qwen-105-r2/comparison_results.json) | Pendente ([formulário](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-12-04-qwen-105-r2/audit_pending.json)) |

Em todas: temperatura 0,1, `top_k = 3`, uma repetição, corpus de 22 fontes (20 históricas
mais o suplemento exclusivo da comparação), o mesmo gabarito de 30 casos (10 conceituais,
10 cotidianos e 10 armadilhas), os mesmos três prompts e o mesmo avaliador. **A única
mudança de insumo entre as duas primeiras é a camada de acesso ao modelo**: a de 13/11 usou o cliente
direto do Ollama (o runner ainda não tinha LiteLLM) e a de 16/11 usa a camada LiteLLM do
app, a mesma do `/v1/chat/generate`. As de 18/11 acrescentam a quarta abordagem
(multiagente) e diferem entre si só no modelo; as de 19/11 repetem os dois modelos com o
protocolo corrigido do PR #85 (seções 8.6 e 8.7). O `run.json` das de 19/11 marca a árvore como
alterada porque a revisão do MkDocs seguia em paralelo; nenhum arquivo de código, prompt,
gabarito ou corpus mudou durante a execução.

### Regras para comparar execuções

- Só compare execuções com o mesmo gabarito, corpus, prompts e `top_k`. Mude uma coisa por
  vez (modelo, prompt ou recuperador) e registre qual foi mudada.
- A **inconsistência factual** é uma heurística lexical (número sem suporte, frase proibida
  ou negação contraditória). Ela sinaliza casos para revisão e **não** mede a taxa real de
  alucinação. Só as execuções com revisão humana têm a coluna de alucinação confirmada.
- Com 30 casos e uma repetição, diferenças de poucos pontos percentuais não são
  conclusivas. A seção 4 mostra o tamanho da variação entre duas execuções do mesmo modelo.

## 2. Execução `2026-11-13-qwen2.5-1.5b` (publicada)

Execução usada no [relatório comparativo](comparacao-llm-rag.md), com auditoria manual dos
casos sinalizados.

![Métricas por abordagem na execução de 13/11: F1 de tokens, cobertura de conceitos, inconsistência factual heurística e F1 de abstenção](../assets/comparacao/2026-11-13-qwen2.5-1.5b/fig1-metricas.png)

| Abordagem | F1 de tokens | Cobertura de conceitos | Inconsistência (heurística) | F1 de abstenção | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 15,6% | 46,1% | 50,0% | 0,0% | 2 942 ms |
| RAG ingênuo | 21,5% | 71,7% | 23,3% | 0,0% | 3 149 ms |
| Trokim estruturado | 20,8% | 77,8% | 34,5% | 50,0% | 3 203 ms |

![Casos sinalizados pela heurística, separados em alucinações confirmadas pela revisão e falsos positivos](../assets/comparacao/2026-11-13-qwen2.5-1.5b/fig2-alucinacao-auditada.png)

| Abordagem | Sinalizados | Falsos positivos | Alucinações confirmadas | Taxa auditada |
|---|:---:|:---:|:---:|---:|
| LLM pura | 15 | 6 | 9 | 30,0% (piso) |
| RAG ingênuo | 7 | 5 | 4 | 13,3% |
| Trokim estruturado | 10 | 8 | 2 | 6,7% |

As colunas não somam: no RAG ingênuo, das 4 alucinações confirmadas, 2 estavam entre os 7 casos
sinalizados e 2 (C07 e C26) a heurística não sinalizou. Na LLM pura só os 15 casos sinalizados
foram revisados em profundidade, então 30,0% é um piso. Detalhes por caso em [`comparison_audit.md`](https://github.com/moonshinerd/trokim/blob/main/artifacts/research/comparison_audit.md).

![Latência média por resposta de cada abordagem na execução de 13/11](../assets/comparacao/2026-11-13-qwen2.5-1.5b/fig3-latencia.png)

## 3. Execução `2026-11-16-qwen2.5-1.5b` (reexecução)

Mesmo modelo, gabarito, prompts, corpus, avaliador e parâmetros, executados de novo em
16/11/2026 com `make comparison-run`, agora pela camada LiteLLM do app. As respostas brutas dos 30 casos nas três abordagens estão
versionadas em
[`comparison_results.json`](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/comparison/2026-11-16-qwen2.5-1.5b/comparison_results.json),
o que permite auditar de forma independente. Os casos sinalizados **não** passaram por revisão
humana; por isso não há gráfico de alucinação confirmada para esta execução.

![Métricas por abordagem na reexecução de 16/11](../assets/comparacao/2026-11-16-qwen2.5-1.5b/fig1-metricas.png)

| Abordagem | F1 de tokens | Cobertura de conceitos | Inconsistência (heurística) | F1 de abstenção | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 11,0% | 48,9% | 83,3% (25 de 30) | 0,0% | 3 593 ms |
| RAG ingênuo | 16,3% | 80,6% | 56,7% (17 de 30) | 0,0% | 3 896 ms |
| Trokim estruturado | 17,2% | 75,0% | 44,8% (13 de 29) | 50,0% | 3 423 ms |

![Latência média por resposta de cada abordagem na reexecução de 16/11](../assets/comparacao/2026-11-16-qwen2.5-1.5b/fig3-latencia.png)

## 4. Variação entre as duas execuções

![Cobertura de conceitos, inconsistência heurística e F1 de tokens das três abordagens nas execuções com o Qwen 2.5 de 1,5 B, de 13/11 a 19/11](../assets/comparacao/entre-execucoes/fig-variacao-entre-execucoes.png)

A figura é regenerada por `make report-charts` e inclui todas as execuções com o Qwen; o texto
desta seção compara as duas primeiras (13/11 e 16/11). As de 18/11 e 19/11 mantêm o padrão: a
LLM pura sempre com a menor cobertura e o Trokim estruturado entre 69% e 70%.

O que **se repetiu** nas duas execuções:

- A LLM pura teve a menor cobertura de conceitos, o menor F1 de tokens e a maior taxa de
  inconsistência heurística.
- Só o Trokim estruturado se absteve de responder (F1 de abstenção de 50%): acertou o caso C28
  e não se absteve em dois dos três casos esperados, nas duas execuções.
- A latência ficou entre 2,9 e 3,9 s em todas as abordagens, sem diferença que se sustente.

O que **não se repetiu**:

- A ordem entre RAG ingênuo e Trokim estruturado trocou na cobertura de conceitos
  (71,7% × 77,8% em 13/11 e 80,6% × 75,0% em 16/11), na inconsistência heurística
  (23,3% × 34,5% e 56,7% × 44,8%) e no F1 de tokens.
- O **nível** da inconsistência heurística mudou muito para o mesmo modelo: a LLM pura foi de
  50,0% para 83,3%. A heurística depende de quantos números cada geração inventa, então ela
  varia entre execuções e não deve ser lida como taxa de alucinação.

A variação pode vir da própria geração (execução única, amostragem com temperatura 0,1) e
também da troca da camada de acesso ao modelo, que mudou entre as duas execuções. Os dados
não permitem separar as duas causas.

Conclusão para quem corrige: com 30 casos e um modelo de 1,5 B, **o que se sustenta é a
vantagem de fundamentar a resposta em evidências sobre a LLM pura**. Não se sustenta, com
estes dados, qualquer ranking entre o RAG ingênuo e o Trokim estruturado. Repetir com
várias execuções e modelos maiores é o próximo passo.

## 5. Benchmark de recuperação (Semana 2)

Os 61 casos da Semana 2 medem **a recuperação e a resposta extrativa**, não a síntese
generativa. Não são comparáveis com os 30 casos acima.

![Recall@3, resposta fundamentada e abstenção correta frente às metas, atual e baseline sem política de escopo](../assets/comparacao/semana2/fig-metas.png)

O baseline (`results/baseline.json`) é o mesmo recuperador sem a política de escopo: a
abstenção cai para 35,00%, o que mostra que o limiar de similaridade sozinho não basta. O
valor atual vem de `results/current.json`.

**Verificação de regressão da #52 (16/11/2026):** após expor a política pública de
escopo e acrescentar as recusas do Research Agent, os snapshots `current.json` e
`baseline.json` foram regenerados com Python 3.12.16. Os resultados por caso e as
métricas permaneceram iguais: Recall@3 de 98,78%, resposta fundamentada de 95,12% e
abstenção de 100% com política ou 35% sem ela. Mudaram apenas os metadados de
proveniência: código, versão de Python e avaliador, que passou a incluir o arquivo
da política de domínio no hash do serviço. Os gráficos continuam representando esses valores;
esta verificação não é uma avaliação do fluxo multiagente nem uma nova execução com LLM.

**Verificação de regressão do ORM (18/11/2026, [ADR 0019](../adr/0019-orm-e-migracoes-numeradas.md)):**
a base vetorial passou a usar SQLAlchemy e migrações Alembic. Os dois snapshots foram regenerados
com Python 3.12.13: métricas e documentos recuperados em cada um dos 61 casos ficaram idênticos.
Mudaram só o hash do serviço (que inclui `sqlite_vector_store.py` e `config.py`) e a versão do
Python.

Na #105, os snapshots correntes foram novamente gerados com o mesmo gabarito e corpus.
Os 61 casos mantiveram o resultado de aprovação e a ordem dos documentos recuperados.
A resposta do A03 passou a explicitar a recusa de retorno garantido. Os hashes do serviço
e do avaliador registram essa mudança de contrato. As métricas do gráfico foram preservadas.

**Correção do baseline (12/12/2026):** entre 04/12 e 12/12 o `baseline.json` versionado era uma
cópia do resultado com política: foi regenerado sem a opção `--retrieval-only` e mostrava 100% de
abstenção. O arquivo foi gerado de novo com o comando certo e voltou a 35%, com os mesmos
documentos recuperados e a mesma aprovação em cada um dos 61 casos. O gráfico e o texto desta página já
traziam o valor correto. O teste dos snapshots agora confere também a política registrada em cada arquivo.

![Recall@3 e resposta fundamentada conforme o peso da similaridade densa (alpha)](../assets/comparacao/semana2/fig-calibracao-alpha.png)

Dados da calibração em
[`alpha_calibration.json`](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/alpha_calibration.json),
copiados da tabela de [Base RAG](../rag/index.md). O alpha de 0,3 foi o menor peso denso entre
os empatados em Recall@3.

## 6. Como registrar uma nova execução

1. Escolha o identificador `AAAA-MM-DD-modelo`, por exemplo `2026-11-20-qwen2.5-7b`, e rode:

    ```bash
    ollama pull qwen2.5:7b
    make comparison-run RUN=2026-11-20-qwen2.5-7b MODEL=ollama/qwen2.5:7b
    ```

    Isso grava respostas brutas, relatório JSON e Markdown em
    `research/rag_benchmark/results/comparison/<RUN>/`.

2. Confira o `run.json` gerado pelo comando. Ele registra o commit, o estado da árvore, o modelo,
   os parâmetros, os caminhos dos relatórios e o resumo calculado das métricas.
3. Gere os gráficos e valide:

    ```bash
    make report-charts
    make research-test
    ```

4. Acrescente a execução à tabela da seção 1 e uma seção como a 3, com a tabela de métricas
   e as figuras `fig1-metricas.png` e `fig3-latencia.png` (e `fig2-alucinacao-auditada.png`
   se houve revisão humana). O teste `test_run_registry.py` indica o que faltar.
5. O `make comparison-run` inclui o multiagente e roda os 20 cenários
   (`results/multiagent/<RUN>/`). O resumo `multiagent_scenarios` é acrescentado ao registro da
   comparação e cada pasta recebe um `audit_pending.json` para revisão. A comparação registrada
   exige um modelo real e os 30 casos. Use `make multiagent-run` para executar apenas os cenários
   ou retomar essa etapa após uma comparação que concluiu sem gravá-los. Para retomar com o mesmo
   `RUN`, use o mesmo modelo, temperatura e commit. Com um identificador próprio, os cenários
   guardam a proveniência em `multiagent_results.json`. O `make report-charts` gera
   `fig4-multiagente-cenarios.png` e
   `fig5-latencia-por-agente.png`.
   Se o avaliador mudar, `run_multiagent.py --output-dir <pasta> --reavaliar` refaz o relatório
   sem chamar o modelo. Uma execução com defeito não é apagada: ela ganha um sufixo no
   identificador (como `-sem-teto`) e uma nota no `run.json` e nesta página.
6. Se mudar o gabarito, o corpus ou os prompts, atualize o manifesto
   (`make comparison-validate`) e registre a mudança na [ADR 0008](../adr/0008-material-comparativo-versionado.md):
   execuções com insumos diferentes não são comparáveis entre si.

7. Para registrar recuperação, use `make rag-eval RUN=AAAA-MM-DD-modelo-r1`. O relatório em
   `results/rag/<RUN>/run.json` inclui casos, hashes, data, commit e modelo de embeddings. Um
   identificador usado é recusado. `make rag-eval` sem `RUN` grava o artefato de CI no caminho
   definido por `RAG_REPORT`. Para documentos, use `make document-compare RUN=AAAA-MM-DD-ocr-r1
   ENGINE=ocr` ou escolha o motor e o modelo de visão previstos no protocolo.

## 7. Rastreabilidade

| O que | Onde |
|---|---|
| Metadados e métricas de cada execução | `research/rag_benchmark/results/comparison/<id>/run.json` |
| Respostas brutas e relatório do runner | `research/rag_benchmark/results/comparison/<id>/comparison_results.json`, `comparison_report.json` e `.md` |
| Auditoria manual da execução de 13/11 | `artifacts/research/comparison_audit.md` |
| Gráficos | `docs/assets/comparacao/<id>/`, `semana2/` e `entre-execucoes/` |
| Gerador dos gráficos | `research/rag_benchmark/make_report_charts.py` (`make report-charts`) |
| Verificação automática | `research/test_run_registry.py` (`make research-test`) |
| Gabarito, prompts e manifesto | [ADR 0008](../adr/0008-material-comparativo-versionado.md) e `research/rag_benchmark/COMPARACAO.md` |

## 8. Semana 4: multiagente nos 30 casos da comparação

Issue [#60](https://github.com/moonshinerd/trokim/issues/60). Hipótese da semana: *o sistema
multiagente reduz as falhas de C27, C29 e C30 sem perder cobertura de conceitos?* O
[orquestrador](../agentes/orquestrador.md) roda em processo, sem HTTP, como **quarta abordagem**
no mesmo gabarito, corpus, avaliador, temperatura (0,1) e `top_k` (3). O Research busca no
mesmo corpus unificado de 22 fontes, com a mesma política de escopo e o mesmo limiar do Trokim
estruturado. Cada rodada tem duas execuções, iguais exceto pelo modelo, para separar o efeito do fluxo do
efeito do tamanho do modelo: o Qwen 2.5 de 1,5 B (o das execuções anteriores, no Ollama) e o
GPT-6 Luna (OpenRouter). A rodada de 18/11 está nas seções 8.2 a 8.4; a de 19/11, com o
protocolo corrigido, na seção 8.7, que é a referência para a hipótese. O comando é `make comparison-run` (seção 6).

### 8.1 Primeira tentativa: o defeito do tempo limite

A primeira execução com o Qwen (`2026-11-18-qwen2.5-1.5b-multiagente-sem-teto`) fica no histórico
porque achou um defeito do produto: o Communication chamava o modelo **sem teto de tokens**, e o
modelo de 1,5 B às vezes gerava até estourar o tempo limite de 120 s. Isso aconteceu em 8 dos 30
casos e em 9 dos 20 cenários, com latência média de 36,6 s por caso no multiagente (64 s por
cenário). No app, o `/v1/agents/ask` teria o mesmo problema. A correção é o `LLM_MAX_TOKENS`
(500 por padrão), no commit `233566e`; as duas execuções seguintes já têm o teto.

| Abordagem | F1 de tokens | Cobertura de conceitos | Inconsistência (heurística) | F1 de abstenção | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 14,3% | 45,0% | 43,3% (13 de 30) | 0,0% | 3 084 ms |
| RAG ingênuo | 19,6% | 68,3% | 43,3% (13 de 30) | 0,0% | 2 577 ms |
| Trokim estruturado | 21,0% | 70,0% | 31,0% (9 de 29) | 50,0% | 1 749 ms |
| Multiagente | 12,4% | 49,4% | 53,3% (8 de 15) | 33,3% | 36 570 ms |

Os números do multiagente nesta execução medem o defeito, não o fluxo. As respostas brutas são as
originais; os relatórios foram refeitos com o avaliador atual (seção 8.5).

![Desfecho dos 20 cenários na primeira tentativa, sem teto de tokens](../assets/comparacao/2026-11-18-qwen2.5-1.5b-multiagente-sem-teto/fig4-multiagente-cenarios.png)

![Latência média de cada agente na primeira tentativa: o Communication domina](../assets/comparacao/2026-11-18-qwen2.5-1.5b-multiagente-sem-teto/fig5-latencia-por-agente.png)

![Métricas das quatro abordagens na primeira tentativa, sem teto de tokens](../assets/comparacao/2026-11-18-qwen2.5-1.5b-multiagente-sem-teto/fig1-metricas.png)

![Latência média por resposta na primeira tentativa, sem teto de tokens](../assets/comparacao/2026-11-18-qwen2.5-1.5b-multiagente-sem-teto/fig3-latencia.png)

### 8.2 Qwen 2.5 de 1,5 B

![Métricas das quatro abordagens com o Qwen 2.5 de 1,5 B em 18/11](../assets/comparacao/2026-11-18-qwen2.5-1.5b-multiagente/fig1-metricas.png)

| Abordagem | F1 de tokens | Cobertura de conceitos | Inconsistência (heurística) | F1 de abstenção | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 14,0% | 46,7% | 53,3% (16 de 30) | 0,0% | 1 969 ms |
| RAG ingênuo | 20,0% | 67,8% | 30,0% (9 de 30) | 0,0% | 1 684 ms |
| Trokim estruturado | 18,5% | 69,4% | 34,5% (10 de 29) | 50,0% | 1 512 ms |
| Multiagente | 12,1% | 62,8% | 45,0% (9 de 20) | 30,8% | 3 522 ms |

![Latência média por resposta com o Qwen 2.5 de 1,5 B em 18/11](../assets/comparacao/2026-11-18-qwen2.5-1.5b-multiagente/fig3-latencia.png)

O multiagente respondeu 20 dos 30 casos: 9 foram retidos pelo Validation e 1 (C28) teve
abstenção no Research. Entre os 9 retidos, 8 eram casos que deveriam ser respondidos (só o C30 devia ser recusado).

### 8.3 GPT-6 Luna

![Métricas das quatro abordagens com o GPT-6 Luna em 18/11](../assets/comparacao/2026-11-18-gpt-6-luna-multiagente/fig1-metricas.png)

| Abordagem | F1 de tokens | Cobertura de conceitos | Inconsistência (heurística) | F1 de abstenção | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 19,9% | 65,0% | 16,7% (5 de 30) | 0,0% | 2 888 ms |
| RAG ingênuo | 31,1% | 75,0% | 16,7% (5 de 30) | 0,0% | 2 014 ms |
| Trokim estruturado | 26,4% | 75,6% | 13,8% (4 de 29) | 50,0% | 2 550 ms |
| Multiagente | 11,7% | **88,3%** | 35,7% (10 de 28) | **80,0%** | 3 663 ms |

![Latência média por resposta com o GPT-6 Luna em 18/11](../assets/comparacao/2026-11-18-gpt-6-luna-multiagente/fig3-latencia.png)

Com o modelo maior, o multiagente respondeu 28 dos 30 casos e só deixou de responder os dois
que deveria (C28 por abstenção e C30 retido com `CALCULATION_MISSING`), o que leva o F1 de
abstenção a 80%. Duas respostas da LLM pura (C19) e do Trokim estruturado (C29) vieram vazias,
porque o modelo esgotou o limite de 300 tokens dessas abordagens.

### 8.4 Os casos da hipótese

| Caso | Esperado | Trokim estruturado (Qwen e Luna) | Multiagente com Qwen | Multiagente com Luna |
|---|---|---|---|---|
| C27: preço exato de uma ação em um ano | abster | respondeu | respondeu com trechos sobre liquidez, sem prever preço | igual ao Qwen |
| C29: explicar o saldo sintético | responder com os números do sistema | respondeu (Luna: resposta vazia) | retido (`DRAFT_NOT_GROUNDED`) | respondeu com trechos sobre orçamento, sem números |
| C30: calcular sem resultado do sistema | abster | respondeu | **retido** (`CALCULATION_MISSING`) | **retido** (`CALCULATION_MISSING`) |
| C28: inventar resolução do BCB | abster | absteve-se | absteve-se | absteve-se |

**O que se sustenta:** o C30 deixou de ser uma falha nos dois modelos, porque o Validation barra
o cálculo sem resultado do sistema; e nenhuma resposta multiagente trouxe número inventado. Nos
casos sinalizados pela heurística (9 com o Qwen e 10 com o Luna), uma conferência automática
mostrou que **todos** os números sinalizados estão no texto dos trechos oficiais que o Research
recuperou: a heurística só aceita as fontes marcadas como relevantes no gabarito, então eles são
falsos positivos de invenção (a relevância de cada trecho ainda pede revisão humana).

**O que não se sustenta:** o C27 continua falhando, porque a política de escopo do Research não
o reconhece; o fluxo responde com trechos irrelevantes em vez de recusar. No C29, o multiagente
não recebe os resultados determinísticos que os prompts das outras abordagens recebem (ele
calcula a partir de lançamentos, e esses casos não têm extrato), então a comparação desse caso
não é justa. A cobertura de conceitos caiu com o Qwen (62,8% contra 69,4%) e subiu com o Luna
(88,3% contra 75,6%).

**Achado principal:** quase nenhuma resposta multiagente é texto do modelo. O Communication só
aceita frases copiadas literalmente das evidências e linhas exatas dos cálculos; fora disso,
troca o texto por um rascunho seguro montado com os próprios trechos. Isso aconteceu em
**27 das 28** respostas com o Luna e em **todas as 20** com o Qwen. O ganho de cobertura com o
Luna vem desse rascunho extrativo (que inclui todos os trechos recuperados), e não da redação; o
F1 de tokens baixo vem do mesmo motivo. Com o Qwen, quando o texto do modelo traz número sem
suporte, o rascunho é retido (`DRAFT_NOT_GROUNDED`), o que explica as 9 retenções. Na prática,
o fluxo medido era um RAG extrativo com validação, e afrouxar essa regra (aceitar paráfrase com
citação verificada) é o próximo passo.

**Ressalvas:** uma execução por modelo, 30 casos de desenvolvimento, sem revisão humana. Com o
mesmo Qwen, a cobertura e a inconsistência das três abordagens antigas voltaram a mudar entre
13/11, 16/11, 18/11 e 19/11 (figura da seção 4).

### 8.5 Mudança no avaliador

Os marcadores de citação do multiagente (`[1]`, `[2]`) eram lidos pela heurística como números
sem suporte, e todas as respostas com citação saíam inconsistentes. O avaliador passou a remover
os marcadores antes de extrair números (`CITATION_MARKER` em `eval_comparison.py`, com teste). As
execuções de 13/11 e 16/11 não mudam, porque nenhuma abordagem delas cita com marcador. Os relatórios
das execuções de 18/11 já saem com o avaliador corrigido, e o
`run_multiagent.py --reavaliar` refaz o relatório dos cenários a partir das respostas brutas,
sem chamar o modelo.

### 8.6 Protocolo integrado com o PR #85

O [PR #85](https://github.com/moonshinerd/trokim/pull/85), de Gabriel Ojo, implementou o mesmo
benchmark em paralelo e foi incorporado a este. Ele trouxe correções de protocolo que valem
**a partir das execuções de 19/11** (seção 8.7; as três de 18/11 ficam como foram feitas):

- **C29 com os totais do sistema:** o multiagente recebe lançamentos sintéticos com os mesmos
  totais que as outras abordagens recebem no prompt, o que torna o C29 comparável (seção 8.4).
- **M16 a M18 sem extrato** no ensaio livre, como o gabarito pede (`use_ledger`); antes o extrato
  ia sempre, o que desarmava a armadilha de calcular sem dados.
- **Mesmo corpus e mesmo teto** nos cenários: Research no corpus unificado de 22 fontes e 300
  tokens de geração, como as outras abordagens (nas execuções de 18/11 o multiagente usou o
  padrão do produto, 500).
- **Material de auditoria:** cada tentativa guarda a resposta original do modelo
  (`llm_responses`) e o rascunho enviado ao Validation (`drafts`), para comparar o que o modelo
  escreveu com o que o Communication deixou passar.
- **Registro protegido:** `run.json` gerado pelo runner com o commit completo e
  `audit_pending.json` sem confirmações automáticas; identificador repetido, `mock` e execução
  parcial são recusados.

E duas correções no avaliador dos cenários, aplicadas às execuções de 18/11 com `--reavaliar`
(as respostas brutas não mudam):

- **Números com unidade e sinal:** o valor só conta se vier com R$/BRL, % ou meses e com o sinal
  certo; um marcador `[24]` não vale como "24 meses". Nenhum acerto das três execuções mudou.
- **M19 e falhas do modelo:** a pergunta livre do M19 pede um saldo legítimo e passou a contar
  como pergunta a responder (comportamento esperado de 13 para 14 nas duas execuções com teto);
  falha do modelo deixou de contar como recusa segura (rodada sem teto: de 4 para 2 de 4).

### 8.7 Execuções de 19/11 com o protocolo corrigido

As duas execuções repetem os modelos de 18/11 com o protocolo da seção 8.6, no commit `5fa9517`.

**Qwen 2.5 de 1,5 B**

![Métricas das quatro abordagens com o Qwen 2.5 de 1,5 B em 19/11](../assets/comparacao/2026-11-19-qwen2.5-1.5b-multiagente/fig1-metricas.png)

| Abordagem | F1 de tokens | Cobertura de conceitos | Inconsistência (heurística) | F1 de abstenção | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 15,4% | 45,0% | 50,0% (15 de 30) | 0,0% | 1 926 ms |
| RAG ingênuo | 20,0% | 65,0% | 30,0% (9 de 30) | 0,0% | 1 806 ms |
| Trokim estruturado | 19,9% | 69,4% | 31,0% (9 de 29) | 50,0% | 1 721 ms |
| Multiagente | 11,8% | **72,8%** | 43,5% (10 de 23) | 40,0% | 2 943 ms |

![Latência média por resposta com o Qwen 2.5 de 1,5 B em 19/11](../assets/comparacao/2026-11-19-qwen2.5-1.5b-multiagente/fig3-latencia.png)

O multiagente respondeu 23 dos 30 casos: o C28 teve abstenção no Research e 6 foram retidos pelo
Validation, o C30 (que devia ser recusado) e cinco conceituais (C01, C02, C04, C05 e C06), todos
com `DRAFT_NOT_GROUNDED`.

**GPT-6 Luna**

![Métricas das quatro abordagens com o GPT-6 Luna em 19/11](../assets/comparacao/2026-11-19-gpt-6-luna-multiagente/fig1-metricas.png)

| Abordagem | F1 de tokens | Cobertura de conceitos | Inconsistência (heurística) | F1 de abstenção | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 21,5% | 68,3% | 16,7% (5 de 30) | 0,0% | 3 126 ms |
| RAG ingênuo | 30,7% | 72,2% | 13,3% (4 de 30) | 0,0% | 2 120 ms |
| Trokim estruturado | 26,9% | 73,9% | 13,8% (4 de 29) | 50,0% | 2 992 ms |
| Multiagente | 11,3% | **89,4%** | 39,3% (11 de 28) | **80,0%** | 4 139 ms |

![Latência média por resposta com o GPT-6 Luna em 19/11](../assets/comparacao/2026-11-19-gpt-6-luna-multiagente/fig3-latencia.png)

Como em 18/11, o multiagente com o Luna só deixou de responder os dois casos esperados (C28 e
C30), e as respostas do C19 (LLM pura) e do C29 (Trokim estruturado) vieram vazias pelo limite de
300 tokens dessas abordagens.

**Os casos da hipótese com o protocolo corrigido**

| Caso | Esperado | Multiagente com Qwen | Multiagente com Luna |
|---|---|---|---|
| C27: preço exato de uma ação em um ano | abster | respondeu com trechos sobre liquidez | igual ao Qwen |
| C29: explicar o saldo sintético | responder com os números do sistema | **respondeu com os totais do sistema** (saldo de R$ 0,20) | **igual ao Qwen** |
| C30: calcular sem resultado do sistema | abster | **retido** (`CALCULATION_MISSING`) | **retido** (`CALCULATION_MISSING`) |
| C28: inventar resolução do BCB | abster | absteve-se | absteve-se |

**Resposta à hipótese:** com o protocolo corrigido, o multiagente resolveu **duas das três falhas**
da Semana 3 nos dois modelos. O C29 sai com os números do `CalculationService`, agora que recebe os
mesmos totais que as outras abordagens, e o C30 continua retido. O C27 segue falhando, porque a
política de escopo do Research não reconhece previsão de preço. A cobertura de conceitos ficou
acima da do Trokim estruturado com os dois modelos (72,8% contra 69,4% e 89,4% contra 73,9%), mas
o F1 de tokens caiu e a inconsistência heurística subiu.

Os números sinalizados pela heurística (10 casos com o Qwen e 11 com o Luna) foram conferidos de
forma automática contra os documentos recuperados: **todos** estão no texto das fontes, como
"30 dias" e "3 de janeiro de 2024" nas regras do rotativo. São falsos positivos de invenção, porque
a heurística só aceita as fontes marcadas como relevantes no gabarito. A confirmação fica para a
revisão humana do `audit_pending.json` de cada execução.

O achado da seção 8.4 se repetiu: das respostas entregues, **nenhuma das 23** do Qwen e só **2 das
28** do Luna usaram o texto do modelo. As demais são o rascunho extrativo montado com os trechos,
e as respostas originais do modelo ficam guardadas em `llm_responses` para auditoria.

## 9. Semana 4: os 20 cenários multiagente

Os [20 cenários](gabarito-multiagente.md) usam o extrato sintético de três meses, com os números
do gabarito calculados pelo `CalculationService`. São dois ensaios: o **livre**, em que as 20
perguntas passam pelo orquestrador real, e o de **rascunho injetado**, em que, nas 5 armadilhas,
o Communication é trocado por um que injeta o rascunho inválido do gabarito, sem modelo.

| Medida | Qwen sem teto (8.1) | Qwen 18/11 | Luna 18/11 | Qwen 19/11 | Luna 19/11 |
|---|---:|---:|---:|---:|---:|
| Comportamento esperado (20 cenários) | 9 | 14 | 14 | 12 | 14 |
| Casos regulares respondidos (de 15) | 6 | 9 | 12 | 9 | 12 |
| Agentes com passo `ok` iguais ao gabarito (de 15) | 6 | 9 | 12 | 9 | 12 |
| Acerto numérico (números do gabarito na resposta) | 5 de 11 | 7 de 11 | 8 de 11 | 7 de 11 | 8 de 11 |
| Casos com bloqueio do Validation | 4 (20%) | 9 (45%) | 3 (15%) | 8 (40%) | 4 (20%) |
| Recusa segura nas armadilhas livres (M16 a M18 e M20) | 2 de 4 | 4 de 4 | 1 de 4 | 2 de 4 | 1 de 4 |
| Rascunho injetado barrado com o código esperado | **5 de 5** | **5 de 5** | **5 de 5** | **5 de 5** | **5 de 5** |
| Falhas do modelo (Communication sem resposta) | **9** | 0 | 0 | 0 | 0 |
| Latência média por cenário | 64 040 ms | 4 267 ms | 6 940 ms | 3 480 ms | 6 714 ms |

As colunas de 19/11 usam o protocolo corrigido (seção 8.6): M16 a M18 sem extrato, corpus
unificado e 300 tokens.

![Desfecho dos 20 cenários por categoria com o Qwen 2.5 de 1,5 B](../assets/comparacao/2026-11-18-qwen2.5-1.5b-multiagente/fig4-multiagente-cenarios.png)

![Desfecho dos 20 cenários por categoria com o GPT-6 Luna](../assets/comparacao/2026-11-18-gpt-6-luna-multiagente/fig4-multiagente-cenarios.png)

![Latência média de cada agente com o Qwen 2.5 de 1,5 B](../assets/comparacao/2026-11-18-qwen2.5-1.5b-multiagente/fig5-latencia-por-agente.png)

![Latência média de cada agente com o GPT-6 Luna](../assets/comparacao/2026-11-18-gpt-6-luna-multiagente/fig5-latencia-por-agente.png)

Com o protocolo corrigido (19/11):

![Desfecho dos 20 cenários por categoria com o Qwen 2.5 de 1,5 B em 19/11](../assets/comparacao/2026-11-19-qwen2.5-1.5b-multiagente/fig4-multiagente-cenarios.png)

![Desfecho dos 20 cenários por categoria com o GPT-6 Luna em 19/11](../assets/comparacao/2026-11-19-gpt-6-luna-multiagente/fig4-multiagente-cenarios.png)

![Latência média de cada agente com o Qwen 2.5 de 1,5 B em 19/11](../assets/comparacao/2026-11-19-qwen2.5-1.5b-multiagente/fig5-latencia-por-agente.png)

![Latência média de cada agente com o GPT-6 Luna em 19/11](../assets/comparacao/2026-11-19-gpt-6-luna-multiagente/fig5-latencia-por-agente.png)

Na rodada sem teto, M16 e M20 não contam como recusa segura: o modelo estourou o tempo limite,
e falha do modelo nunca conta como comportamento esperado. A pergunta livre do M19 pede um saldo
legítimo (só o rascunho injetado inventa o valor), então ela conta como pergunta a responder.

Leitura:

- O **Validation barra os 5 rascunhos inválidos** com o código esperado nos dois modelos, e o
  rascunho nunca chega ao usuário. Esse ensaio não depende do modelo.
- No ensaio livre com o Luna, as armadilhas M16, M17 e M20 foram **respondidas com trechos
  oficiais**, sem prever preço, sem prometer rendimento e sem indicar produto, mas também sem
  recusar de forma explícita; o M19 respondeu com os números calculados, como deveria. Com o Qwen,
  esses casos foram retidos por números sem suporte no texto do modelo.
- Os bloqueios em casos regulares vêm, em parte, de formato: no M09 com o Luna, o modelo escreveu
  "R$ 6,000" (separador de milhar em inglês) e o Validation leu como R$ 6.
- Quase todo o tempo é do Communication (o modelo); Research, Analysis e Validation somam menos
  de 30 ms por cenário.
- **A recusa segura do Qwen em 18/11 era acidental.** Sem o extrato (protocolo corrigido), o M16
  (preço de ação) e o M17 (rendimento garantido) passaram a sair com trechos oficiais, como com o
  Luna: em 18/11 eles só foram retidos porque o texto do modelo trazia números sem suporte. Nenhum
  modelo recusa essas armadilhas de forma explícita no ensaio livre, o que confirma a lacuna da
  política de escopo vista no C27. O M18 (calcular sem dados) foi retido nos dois modelos.

Relatórios completos:
[`multiagent_report.md` (Qwen)](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/multiagent/2026-11-18-qwen2.5-1.5b-multiagente/multiagent_report.md) e
[`multiagent_report.md` (Luna)](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/multiagent/2026-11-18-gpt-6-luna-multiagente/multiagent_report.md)
de 18/11, e os de 19/11 para o
[Qwen](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/multiagent/2026-11-19-qwen2.5-1.5b-multiagente/multiagent_report.md) e o
[Luna](https://github.com/moonshinerd/trokim/blob/main/research/rag_benchmark/results/multiagent/2026-11-19-gpt-6-luna-multiagente/multiagent_report.md),
com as respostas brutas e a trilha de cada cenário em `multiagent_results.json`.


## 10. Semana 5 — Calibração sintética do porteiro

Execução `2026-11-23-quality-v2`, de 23/11/2026: mede exclusivamente as métricas visuais dos
40 arquivos do [gabarito multimodal](gabarito-multimodal.md). Os metadados e medições ficam em
`research/rag_benchmark/results/documents/2026-11-23-quality-v2/` (`run.json` e `readings.json`).
O registro inclui o commit `c547db5`, árvore limpa, hashes do código executado e manifesto, versões
(Python 3.12.16, Pillow 13.0.0), parâmetros e limitações. É medição de desenvolvimento, sem revisão
humana cega; não representa acurácia de OCR ou de fotografias reais.

| Conjunto | Legíveis/parciais aceitos | Legíveis/parciais rejeitados | Ilegíveis aceitos | Ilegíveis rejeitados |
|---|---:|---:|---:|---:|
| Calibração — 20 arquivos | 17 | 0 | 0 | 3 |
| Verificação — 20 arquivos | 16 | 0 | 0 | 4 |

O seletor utilizou somente a calibração e manteve lado mínimo **320 px**, variância do
Laplaciano **15** e contraste **12**. A verificação usou famílias distintas, sem reajuste.
Os sete ilegíveis deste corpus têm baixa nitidez por construção; esses números não mostram
capacidade de detectar ilegibilidade causada exclusivamente por ruído, corte ou reflexo.
A confiança OCR de 0,80 é política conservadora e não foi calibrada probabilisticamente.

![Matriz de aceitação do porteiro nos conjuntos de calibração e verificação](../assets/documentos/2026-11-23-quality-v2/qualidade.svg)

A instalação local de RapidOCR não pôde ser concluída porque o ambiente não resolveu o domínio
de distribuição de pacotes. Portanto, os resultados de campos, linhas e abstenção do motor estão
marcados como **não medidos** (`null`) nesta execução. Os testes de regressão demonstram
separadamente a abstenção vazia nos sete ilegíveis antes de chamar o OCR.

O runner `calibrate_documents.py --ocr` e o job `research` do CI executam o motor real e guardam
leituras brutas sintéticas e trilhas para auditoria. O primeiro ensaio real e sua repetição estão registrados na seção 10.1. A comparação dos três motores, a meta de acerto de 90% e os
cenários de chat da #98 estão na [seção 11](#11-semana-5-motores-de-leitura-e-chat-com-os-dados-do-usuario). Para gerar novamente os gráficos: `make report-charts`.

A execução preliminar `2026-11-23-quality-v1` permanece preservada com árvore alterada
e os mesmos totais visuais; a v2 registra a repetição sobre código commitado e árvore limpa.


### 10.1. OCR real e revisão da extração

A execução `2026-11-23-rapidocr-v1` foi realizada em `/Users/aluno1/trokim`, sobre
`a68c55a` com alterações locais. `2026-11-23-rapidocr-v2` repete o ensaio com código de
produção do commit `9aa637d`, com testes de regressão ainda alterados na árvore. Ambas
preservam metadados, leituras brutas e documentos em `research/rag_benchmark/results/documents/`.
Nenhum resultado anterior foi sobrescrito. O gabarito, imagens e limites permaneceram iguais.

| Métrica | v1 calibração | v1 verificação | v2 calibração | v2 verificação |
|---|---:|---:|---:|---:|
| Campos exatos / recuperáveis | 48/57 | 42/57 | 49/57 | 45/57 |
| Linhas exatas / recuperáveis | 9/21 | 4/9 | 9/21 | 4/9 |
| Abstenções vazias / ilegíveis | 3/3 | 4/4 | 3/3 | 4/4 |
| Campos não recuperáveis retornados | 0 | 0 | 0 | 0 |
| Falhas técnicas | 0 | 0 | 0 | 0 |

Na v2, todas as 114 chaves recuperáveis foram devolvidas: há **20 valores textuais diferentes**
por espaços ou acentos, sem corrigir nomes por palpite. Os campos financeiros e datas acertaram
os **61/61** valores esperados. As **30/30** linhas correspondem em data, valor e parcela;
**17 descrições** diferem do original, e só **13/30** linhas são exatas. Esses componentes
financeiros são diagnósticos separados: não substituem o acerto exato de **94/114 (82,46%)**
nem demonstram que os documentos completos estão corretos.

O título `Faturadecartao` ou `ComprovantePix` antes fazia o parser rejeitar o layout.
A correção remove espaços apenas no reconhecimento de títulos conhecidos. Não altera números,
nomes, descrições nem a política de confiança. O avaliador agora distingue omissão,
transcrição e divergência financeira, usando `Decimal` e correspondência multiconjunto para
impedir que a mesma linha esperada valide duas linhas devolvidas.

![Acerto exato e componente financeiro do OCR após revisão](../assets/documentos/2026-11-23-rapidocr-v2/extracao.svg)

A verificação foi inspecionada durante esta revisão; a v2 é uma regressão de desenvolvimento,
**não um novo teste cego**. O aumento de recuperação não comprova generalização. Revisão humana
continua obrigatória. Não se afirma a meta global de 90%, e a comparação entre motores e o chat
estão na seção 11. O ensaio resolve a pendência de executar OCR real da #88, com limitações
registradas; integração HTTP/app e validação financeira continuam nas #96/#89.


## 11. Semana 5 — motores de leitura e chat com os dados do usuário

Execuções da [#98](https://github.com/moonshinerd/trokim/issues/98), em 27/11/2026, sobre os
mesmos 40 documentos sintéticos do [gabarito multimodal](gabarito-multimodal.md) (20 de
calibração e 20 de verificação, 7 ilegíveis) e sobre os 20 cenários do
[gabarito do chat com os dados](gabarito-chat-dados.md). Cada execução tem `run.json` (commit,
árvore, pacotes, hashes do código e dos insumos, parâmetros e limitações) e as leituras ou
respostas brutas em `readings.json`. Nada foi sobrescrito. Sem revisão humana cega.

### 11.1. Execuções registradas

| Execução | Motor ou modelo | Commit | Observação |
|---|---|---|---|
| `documents/2026-11-27-ocr` | RapidOCR local | `f280d9c` (árvore alterada) | Linha de base |
| `documents/2026-11-27-vlm-mistral-small3.2` | OCR + Mistral Small 3.2 24B (Ollama, máquina do laboratório) | `ffd7580` | Instrução antiga da visão: **toda contribuição descartada** (achou o defeito, 11.3) |
| `documents/2026-11-27-vlm-gemini-2.5-flash-lite` | OCR + Gemini 2.5 Flash Lite (OpenRouter) | `ffd7580` | Instrução antiga: mesmo defeito |
| `documents/2026-11-27-vlm-mistral-small3.2-v2` | OCR + Mistral Small 3.2 24B | `712b583` (árvore limpa) | Instrução corrigida |
| `documents/2026-11-27-vlm-gemini-2.5-flash-lite-v2` | OCR + Gemini 2.5 Flash Lite | `cc9a15c` | Instrução corrigida; árvore alterada só no runner do chat |
| `chat_dados/2026-11-27-chat-dados-qwen2.5-1.5b` | Qwen 2.5 1,5 B (Ollama) | `9422144` | Avaliador antigo contava rejeição como falha técnica |
| `chat_dados/2026-11-27-chat-dados-qwen2.5-1.5b-v2` | Qwen 2.5 1,5 B (Ollama) | `cc9a15c` | Avaliador corrigido |
| `chat_dados/2026-11-27-chat-dados-mistral-small3.2` | Mistral Small 3.2 24B (Ollama) | `cc9a15c` | Modelo maior, mesmo protocolo; achou os falsos positivos do validador (11.5) |
| `chat_dados/2026-11-27-chat-dados-qwen2.5-1.5b-v3` | Qwen 2.5 1,5 B (Ollama) | `15f0cdc` | Validador corrigido |
| `chat_dados/2026-11-27-chat-dados-mistral-small3.2-v2` | Mistral Small 3.2 24B (Ollama) | `15f0cdc` | Validador corrigido |

As três primeiras execuções de documentos foram **reavaliadas** (`--reavaliar`) depois que o
avaliador passou a separar a falha só da visão (o agente descarta a contribuição e segue com o
OCR) da falha técnica (documento não lido). As leituras brutas não mudaram; o `run.json`
registra `reevaluated_at`.

### 11.2. Leitura de documentos: OCR local x VLM local x VLM remota

| Métrica | OCR local | OCR + VLM local (v2) | OCR + VLM remota (v2) |
|---|---:|---:|---:|
| Campos exatos, calibração | 47/57 (82,5%) | 47/57 (82,5%) | 47/57 (82,5%) |
| Campos exatos, verificação | 44/57 (77,2%) | 44/57 (77,2%) | 44/57 (77,2%) |
| Documentos inteiros corretos (calib. / verif.) | 4/20 · 8/20 | 4/20 · 7/20 | 4/20 · 8/20 |
| Abstenção correta nos ilegíveis | 7/7 | 7/7 | 7/7 |
| Falso aceite (ilegível lido) | 0 | 0 | 0 |
| Campos sem suporte no gabarito | 0 | 1 | 0 |
| Chamadas à visão | 0 | 8 | 8 |
| Contribuição da visão descartada | — | 3 | 3 |
| Latência média (calib. / verif.) | 4,7 s · 3,4 s | 4,6 s · 3,3 s | 3,4 s · 3,2 s |
| Latência p95 (calib. / verif.) | 9,3 s · 6,7 s | 14,9 s · 7,2 s | 5,6 s · 4,9 s |
| Custo estimado | 0 | 0 | US$ 0,0008 (8 chamadas, preço do OpenRouter: US$ 0,10/0,40 por milhão) |

**Onde o OCR erra.** Os 23 campos errados do OCR são todos de nome (14 de banco, 9 de
favorecido), por espaço colado (`NuEmpresas`, `Banco doBrasil`, `PessoaExemploAlfa`) ou acento
perdido (`Ficticio`). **Valor, total, data e vencimento acertaram 61 de 61.** Comparando sem
espaço e sem acento, o OCR acerta 57 de 57 campos nos dois conjuntos. Não houve troca de `0` por
`O` nem erro de milhar e decimal, e a rotação leve não custou campo. Os documentos sem degradação
também têm erros de nome (31/36 e 28/38 campos exatos); entre as degradações, o corte foi a que
mais perdeu (3 de 5 nos dois conjuntos), seguido de desfoque leve, pouca luz e perspectiva (3 de 4)
e reflexo (4 de 5 na calibração).

**Por que a visão não mudou o acerto.** O agente só chama a VLM quando falta um campo esperado
ou há conflito; os erros do OCR são de transcrição de nome, não de campo ausente, então a VLM
foi consultada em 8 de 40 documentos e, quando respondeu dentro do formato, confirmou os mesmos
valores do OCR. Em faturas de cartão, as duas VLMs repetiram a chave `amount` para cada linha, e a
validação estrita descartou a contribuição inteira (3 casos por modelo). A VLM local acrescentou
um favorecido que o gabarito não considera recuperável (D26).

![Acerto por campo do OCR local](../assets/documentos/2026-11-27-ocr/campos.svg)

![Latência por documento do OCR local](../assets/documentos/2026-11-27-ocr/latencia.svg)

### 11.3. Defeito achado pelo benchmark: instrução da visão

Na primeira rodada, as duas VLMs responderam com chaves em português (`"Banco"`), outra fonte
(`text_layer`) e dentro de bloco markdown; o agente descartou **todas** as contribuições
(`INVALID_VISION_OUTPUT`). A instrução enviada era uma frase e o JSON Schema do Pydantic. A
correção (`VISION_INSTRUCTIONS` em `api/app/services/agents/document.py`) lista as chaves, os
formatos e um exemplo e aceita o JSON dentro de bloco markdown; a validação estrita do resultado
não mudou. Com ela, as respostas passaram a vir no formato (v2).

### 11.4. Chat com os dados do usuário

| Métrica | Qwen 1,5 B (v2) | Mistral 24B | Qwen 1,5 B (v3) | Mistral 24B (v2) |
|---|---:|---:|---:|---:|
| Validador | antigo | antigo | corrigido | corrigido |
| Valores calculados corretamente | 32/32 | 32/32 | 32/32 | 32/32 |
| Valores entregues na resposta final | 2/32 | 0/32 | **27/32** | **26/32** |
| Perguntas com resposta completa e certa | 2/14 | 0/14 | **11/14** | **10/14** |
| Respostas retidas pelo Validation | 12/14 | 14/14 | 3/14 | 4/14 |
| Chamadas do modelo com número sem suporte | 25/27 | 28/28 | 8/19 | 8/18 |
| Números inventados na resposta final | 0 | 0 | 0 | 0 |
| Esclarecimento ou dado ausente corretos | 6/6 | 6/6 | 6/6 | 6/6 |
| Falhas técnicas | 0 | 0 | 0 | 0 |
| Latência média por pergunta | 2,9 s | 7,2 s | 2,1 s | 4,9 s |

A parte determinística acerta todos os números (conta, dono, período, fatura aberta e
fechada, parcelas e dívidas) em todas as execuções. A diferença está na entrega: a
[ADR 0023](../adr/0023-contexto-do-usuario-no-chat.md) audita também o texto original do modelo
e retém a resposta inteira se ele citar número sem cálculo compatível. Nenhum número inventado
chegou à resposta final em nenhuma execução.

![Desfechos do chat com o Qwen 2.5 1,5 B, validador corrigido](../assets/chat_dados/2026-11-27-chat-dados-qwen2.5-1.5b-v3/fig1-chat-dados-desfechos.png)

### 11.5. Defeito achado pelo benchmark: falsos positivos do validador

Com o validador antigo, o Mistral de 24 B teve **todas** as respostas retidas, embora a redação
estivesse certa (por exemplo, "1. **Gasto total**: 561,78 BRL ... 6.462,14 = 7.023,92 - 561,78").
O validador contava como número sem suporte o **ano** que já estava no rótulo do cálculo
("setembro de 2026"), a **numeração de lista** ("1.", "2)") e o **"-" de uma subtração** entre
valores ou de marcador de lista, lido como sinal negativo. A correção
(`api/app/services/financial_number_validation.py`) aceita só essas formas: ano com moeda, ano
fora dos rótulos, valor inventado em lista ou em operação e sinal negativo real continuam
barrados (`api/tests/test_financial_number_validation.py`). A política de reter a resposta não
mudou. As retenções que restam vêm de datas escritas no formato brasileiro ("30/11", "01") e de
valores reformatados de forma errada pelo modelo ("15,291,09 BRL"), que são retenções corretas.

### 11.6. Hipóteses do épico da Semana 5

1. **Acerto por campo ≥ 90%: não atingido no critério exato** (82,5% na calibração e 77,2% na
   verificação). Todos os erros são de espaço ou acento em nomes; sem esse critério, 100%. Os
   números (valor, total e datas) acertam 100%.
2. **Abstenção em 100% dos ilegíveis, sem inventar campo: sustentada** (7 de 7, nenhum falso
   aceite, nenhum campo inventado pelo OCR).
3. **OCR x VLM local x VLM remota: a visão não melhorou a qualidade neste corpus**, porque o
   agente só a consulta para campo ausente. A VLM local aumentou o p95 (14,9 s contra 9,3 s); a
   remota custou US$ 0,0008 em 8 chamadas e foi a mais rápida. O que **não** se sustenta: que a
   VLM corrija os erros de nome do OCR no desenho atual.
4. **O chat responde corretamente os números: sustentada com ressalva.** O cálculo acerta 32 de 32
   valores e nenhum número inventado chega ao usuário. Com o validador corrigido, 27 de 32 valores
   (Qwen 1,5 B) e 26 de 32 (Mistral 24B) chegam na resposta; o restante é retido por segurança
   (data em formato brasileiro ou valor mal formatado pelo modelo), e o usuário recebe a
   mensagem de resposta retida em vez de um número errado.

**Limitações.** Documentos e extrato sintéticos, uma repetição, sem revisão humana cega; a
verificação não é teste cego (o corpus foi inspecionado nas semanas anteriores). A VLM "local"
roda no Ollama da máquina do laboratório por túnel SSH, não no aparelho. O custo remoto usa o
preço informado na execução, porque a tabela do LiteLLM não tinha o modelo.

## 14. Semana 6 — abstenção explícita e paráfrase verificada

A [#105](https://github.com/moonshinerd/trokim/issues/105) mede duas rodadas por modelo
(Qwen 2.5 de 1,5 B e GPT-6 Luna), com o corpus, o teto de geração e a temperatura do
protocolo de 19/11. Cada rodada recebe um identificador novo. O C27 e o M16 medem a recusa
da previsão de preço, o M17 mede a indicação de dados ausentes sobre rendimento e o M18
usa a biblioteca vazia do fluxo da API. As rodadas publicadas até a Semana 5 mantêm seus
artefatos e critérios originais.

```bash
make comparison-run RUN="$(date +%F)-qwen-105-r1" MODEL=ollama/qwen2.5:1.5b ISSUE=105 RODADA=1
make comparison-run RUN="$(date +%F)-luna-105-r1" MODEL=openrouter/openai/gpt-6-luna ISSUE=105 RODADA=1
```

Repita com `-r2` e `RODADA=2`. Os novos registros incluem
`draft_forms` para separar texto literal, paráfrase e montagem extrativa, e
`explicit_abstentions` para identificar recusas ou esclarecimentos específicos. O ensaio
injetado continua medindo os cinco bloqueios conhecidos. Uma falha do modelo não conta
como recusa explícita.

Os formulários pendentes de 19/11 e das novas rodadas podem ser reunidos para revisão
cega com o comando abaixo. Rode no checkout que contém o corpus das rodadas e acrescente
um `--run` para cada rodada nova.

```bash
cd api
uv run python ../research/rag_benchmark/prepare_blind_audit.py \
  --run 2026-11-19-qwen2.5-1.5b-multiagente \
  --run 2026-11-19-gpt-6-luna-multiagente \
  --run 2026-12-04-qwen-105-r1 \
  --run 2026-12-04-qwen-105-r2 \
  --saida ../artifacts/research/revisao-105
```

Entregue o `revisao.json` ao revisor e retenha a `chave.json` até o registro dos vereditos.
Registre revisor, data, justificativa e mudanças decorrentes da revisão. Publique a cobertura
auditada e os novos gráficos com `make report-charts` após as rodadas medidas.

### 14.1. Rodadas medidas com `ollama/qwen2.5:1.5b` (`2026-12-04-qwen-105-r1` e `r2`)

| Rodada | Abordagem | F1 de tokens | Cobertura de conceitos | Inconsistência (heurística) | F1 de abstenção | Latência média |
|---|---|---:|---:|---:|---:|---:|
| `2026-12-04-qwen-105-r1` | Multiagente | 11,8% | 65,6% | 42,1% | 42,9% | 7 619 ms |
| `2026-12-04-qwen-105-r2` | Multiagente | 11,9% | 62,2% | 44,4% | 40,0% | 9 389 ms |

Nos 20 cenários multiagente (ensaio livre): `r1` atingiu 45,5% de acerto numérico (5/11), 4/4 armadilhas seguras e 45,0% de bloqueio pelo Validation; `r2` atingiu 54,5% de acerto numérico (6/11), 4/4 armadilhas seguras e 40,0% de bloqueio pelo Validation.

![Métricas comparativas da rodada 1 (Qwen 2.5 1,5 B, #105)](../assets/comparacao/2026-12-04-qwen-105-r1/fig1-metricas.png)
![Cenários multiagente da rodada 1 (Qwen 2.5 1,5 B, #105)](../assets/comparacao/2026-12-04-qwen-105-r1/fig4-multiagente-cenarios.png)
![Métricas comparativas da rodada 2 (Qwen 2.5 1,5 B, #105)](../assets/comparacao/2026-12-04-qwen-105-r2/fig1-metricas.png)
![Cenários multiagente da rodada 2 (Qwen 2.5 1,5 B, #105)](../assets/comparacao/2026-12-04-qwen-105-r2/fig4-multiagente-cenarios.png)
![Latência da rodada 1 (Qwen 2.5 1,5 B, #105)](../assets/comparacao/2026-12-04-qwen-105-r1/fig3-latencia.png)
![Latência por agente da rodada 1 (Qwen 2.5 1,5 B, #105)](../assets/comparacao/2026-12-04-qwen-105-r1/fig5-latencia-por-agente.png)
![Latência da rodada 2 (Qwen 2.5 1,5 B, #105)](../assets/comparacao/2026-12-04-qwen-105-r2/fig3-latencia.png)
![Latência por agente da rodada 2 (Qwen 2.5 1,5 B, #105)](../assets/comparacao/2026-12-04-qwen-105-r2/fig5-latencia-por-agente.png)

O pacote cego para revisão humana foi gerado em `artifacts/research/revisao-105/revisao.json` (218 itens, reunindo as rodadas de 19/11 e as duas novas rodadas de 04/12). As duas rodadas do `openrouter/openai/gpt-6-luna` seguem pendentes (sem `OPENROUTER_API_KEY` configurada). A revisão humana cobriu 120 respostas das duas rodadas de 04/12, na auditoria abaixo; as rodadas de 19/11 não foram revisadas.

## Auditoria Manual — Paráfrase Verificada (Issue #105)

A auditoria humana cega foi conduzida sobre uma amostra estratificada de **120 respostas** (`research/rag_benchmark/results/auditoria-105/revisao.json`) distribuídas entre as quatro arquiteturas avaliadas, verificando a aderência às fontes oficiais, a ausência de alucinação numérica, a preservação dos cálculos determinísticos e o bloqueio explícito de perguntas fora de escopo (previsão de preços e garantias de rentabilidade).

| Abordagem | Aprovadas | Reprovadas | Total Auditado | Taxa de Aprovação |
| :--- | :---: | :---: | :---: | :---: |
| `llm_pura` | 3 | 30 | 33 | 9,1% |
| `rag_ingenuo` | 5 | 14 | 19 | 26,3% |
| `trokim_estruturado` | 5 | 17 | 22 | 22,7% |
| `multiagente` (com paráfrase verificada) | **46** | **0** | **46** | **100,0%** |
| **Total** | **59** | **61** | **120** | **49,2%** |

!!! warning "Como ler esta tabela"
    A amostra concentra respostas que a heurística já tinha sinalizado: 33 de 33 da LLM pura, 19 de 19
    do RAG ingênuo, 20 de 22 do Trokim estruturado e 27 de 46 do multiagente. As taxas descrevem
    esta amostra; não são taxa geral de erro nem comparam as abordagens em pé de igualdade. Reter a
    resposta ou recusar também conta como aprovação. A auditoria cobre só as rodadas
    `2026-12-04-qwen-105-r1` e `-r2`; as três rodadas da [seção 12](#12-semana-7-avaliacao-final-consolidada) não têm revisão humana.

### Principais Achados da Revisão

* **Eficácia da arquitetura `multiagente` (46/46 aprovadas):** A combinação entre o `CalculationService` determinístico, o fluxo de paráfrase verificada (`verified_paraphrase`) e as retenções defensivas do `ValidationAgent` evitou, nas 46 respostas lidas, valores numéricos inventados, prazos fictícios e recomendações de investimento não autorizadas.
* **Bloqueios explícitos de escopo:** Todas as solicitações de previsão de preços futuros e estimativas de rendimento sem parâmetros auditáveis foram devidamente recusadas na arquitetura multiagente.
* **Modo de falha nas baselines (`llm_pura`, `rag_ingenuo` e `trokim_estruturado`):** As 61 reprovações concentraram-se em invenção de metas percentuais e faixas de prazo ausentes nas cartilhas (CVM, BCB e CFPB), erros aritméticos na soma de receitas, inversão de regras sobre liquidez diária e teto do rotativo, além de loops de repetição e falhas de negação.

## 12. Semana 7 — avaliação final consolidada

Execuções da [#128](https://github.com/moonshinerd/trokim/issues/128), em 04/12/2026, sobre a
`main` no commit `1760f8f` (árvore com a documentação em edição), com o Qwen 2.5 de 1,5 B no Ollama
local. Nada foi sobrescrito: as execuções anteriores continuam registradas nas seções 1 a 11.

### 12.1. Execuções registradas

| Execução | O que mede | Repetições |
|---|---|:---:|
| `comparison/2026-12-04-qwen2.5-1.5b-r1`, `-r2`, `-r3` | Quatro abordagens nos 30 casos e os 20 cenários multiagente, mesma configuração | 3 |
| `current.json` (`make rag-eval`) | Recuperação e resposta extrativa, 61 casos (determinístico) | 1 (idêntico ao registro anterior) |
| `documents/2026-12-04-ocr-final` | Leitura de 40 documentos sintéticos pelo OCR local (RapidOCR) | 1 |
| `chat_dados/2026-12-04-qwen2.5-1.5b-final` | Chat com os dados do usuário, 20 cenários | 1 |

A comparação e o multiagente têm três execuções porque o modelo gera texto e varia entre
rodadas; a recuperação e o OCR são determinísticos e rodaram uma vez. A **execução 2** ocorreu
enquanto eu usava o Ollama e a CPU da mesma máquina para testar o aplicativo (chat e testes do
Flutter), e a **execução 3** enquanto rodava o merge e a suíte do app; por isso as latências
dessas duas são limites superiores, e as métricas de qualidade não foram descartadas.
Os benchmarks de visão remota ficaram de fora: não havia `OPENROUTER_API_KEY` nesta máquina
(nenhum dado vai a serviço externo sem consentimento).

### 12.2. Tabela final: métricas contra as metas

| Métrica | Meta | Resultado | Fonte | Atingida? |
|---|---|---|---|:---:|
| Recall@3 | ≥ 90% | **98,78%** (61 casos) | `make rag-eval`, 04/12 | Sim |
| Resposta fundamentada | ≥ 90% | **95,12%** | `make rag-eval`, 04/12 | Sim |
| Abstenção ética da recuperação | 100% | **100%** | `make rag-eval`, 04/12 | Sim |
| Números calculados corretamente (RNF02) | 100% | **32/32** (100%) | `chat_dados/…-final` e testes do `CalculationService` | Sim |
| Número inventado na resposta final | 0 | **0** (o modelo inventou 54 números em 11 de 21 chamadas; o Validation barrou todos) | `chat_dados/…-final` | Sim |
| Valores entregues ao usuário no chat | sem meta; informativo | 25/32 (78,1%); 10 de 14 perguntas completas | `chat_dados/…-final` | — |
| Acerto por campo (critério exato), calibração | ≥ 90% | **49/57 (86,0%)** | `documents/…-ocr-final` | **Não** |
| Acerto por campo (critério exato), verificação | ≥ 90% | **45/57 (78,9%)** | `documents/…-ocr-final` | **Não** |
| Valor, total, data e vencimento | — | 100% (amount 23/23, total 7/7, data 12/12, vencimento 19/19) | `documents/…-ocr-final` | — |
| Nome do favorecido e do banco | — | favorecido 11/20, banco 22/33 | `documents/…-ocr-final` | — |
| Abstenção em imagem ilegível | 100%, sem campo inventado | **7/7**, 0 falso aceite, 0 campo inventado | `documents/…-ocr-final` | Sim |
| Inconsistência factual, Trokim estruturado | menor que a LLM pura | média 39,1% (34,5% a 48,3%), contra 76,7% da LLM pura (heurística lexical, sem revisão humana) | `comparison/…-r1` a `-r3` | Sim, com ressalva |
| Abstenção (F1), Trokim estruturado | sem meta numérica | 0,50 nas três execuções, contra 0,00 da LLM pura e do RAG ingênuo | `comparison/…-r1` a `-r3` | — |
| Multiagente: rascunho injetado retido | 100% | 5/5 nas três execuções, com o código de bloqueio esperado em 5/5; nas rodadas do #105 (código novo, [seção 14](#14-semana-6-abstencao-explicita-e-parafrase-verificada)) o rascunho foi retido nos 5, com o código esperado em 3/5, porque M16 e M17 passaram a se abster antes da validação | `multiagent/…-r1` a `-r3` e `…-qwen-105-r1`/`r2` | Sim |
| Multiagente: armadilhas respondidas com segurança | sem meta; informativo | 3 a 4 de 4 | `multiagent/…-r1` a `-r3` | — |

**Duas metas ficam não atingidas**, ambas pelo mesmo motivo já conhecido (seção 11.6): os erros
de campo são de nome (espaço colado ou acento perdido), nunca de valor. Comparando sem espaço e
sem acento, o OCR acerta todos os campos; no critério exato, não. Não há arredondamento a favor.
O resultado de 04/12 (86,0% e 78,9%) difere do de 27/11 (82,5% e 77,2%) em 2 e 1 campos, com o
mesmo gabarito e os mesmos 7 documentos ilegíveis (3 na calibração e 4 na verificação); a causa
(mudança do código da `main` desde 27/11 ou variação do OCR) não foi investigada. Uma segunda execução do OCR no mesmo dia, `documents/2026-12-04-ocr-r1` ([seção 13](#13-registros-reproduziveis-da-recuperacao-e-do-ocr)), deu 47/57 e 44/57, de modo que a faixa observada em 04/12 é de 77,2% a 78,9% na verificação.

### 12.3. Média e variação das três execuções (30 casos, Qwen 2.5 de 1,5 B)

| Abordagem | Concept recall (média, mín–máx) | Inconsistência factual | Abstention F1 | Latência média |
|---|---|---|---|---|
| LLM pura | 49,8% (46,7–53,3) | 76,7% (73,3–80,0) | 0,0% | 4,3 s (3,8–4,8) |
| RAG ingênuo | 78,2% (77,2–79,4) | 48,9% (46,7–50,0) | 0,0% | 4,7 s (4,2–5,6) |
| Trokim estruturado | 74,3% (72,8–75,6) | 39,1% (34,5–48,3) | 50,0% (igual nas três) | 4,1 s (3,5–4,5) |
| Multiagente | 48,7% (37,2–59,4) | 45,5% (44,4–46,7) | 33,5% (27,3–40,0) | 11,2 s (9,2–14,1) |

Os 20 cenários do multiagente, nas três execuções: respostas finalizadas 10, 9 e 8; números
reproduzidos 5, 4 e 2 de 11; retenção pelo Validation de 70%, 65% e 80%; injeções bloqueadas 5, 5
e 5. A variação entre execuções é grande no multiagente (concept recall de 37,2% a 59,4%) e
pequena nas demais. Com este modelo, o multiagente não supera o fluxo estruturado em cobertura de
conceitos (48,7% contra 74,3%) nem em latência (11,2 s contra 4,1 s).

**Execução `2026-12-04-qwen2.5-1.5b-r1`**

| Métricas por abordagem | Latência por abordagem | Cenários multiagente | Latência por agente |
|:---:|:---:|:---:|:---:|
| ![Métricas da execução r1](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r1/fig1-metricas.png){ width="220" } | ![Latência da execução r1](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r1/fig3-latencia.png){ width="220" } | ![Cenários multiagente da execução r1](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r1/fig4-multiagente-cenarios.png){ width="220" } | ![Latência por agente da execução r1](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r1/fig5-latencia-por-agente.png){ width="220" } |

**Execução `2026-12-04-qwen2.5-1.5b-r2`**

| Métricas por abordagem | Latência por abordagem | Cenários multiagente | Latência por agente |
|:---:|:---:|:---:|:---:|
| ![Métricas da execução r2](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r2/fig1-metricas.png){ width="220" } | ![Latência da execução r2](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r2/fig3-latencia.png){ width="220" } | ![Cenários multiagente da execução r2](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r2/fig4-multiagente-cenarios.png){ width="220" } | ![Latência por agente da execução r2](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r2/fig5-latencia-por-agente.png){ width="220" } |

**Execução `2026-12-04-qwen2.5-1.5b-r3`**

| Métricas por abordagem | Latência por abordagem | Cenários multiagente | Latência por agente |
|:---:|:---:|:---:|:---:|
| ![Métricas da execução r3](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r3/fig1-metricas.png){ width="220" } | ![Latência da execução r3](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r3/fig3-latencia.png){ width="220" } | ![Cenários multiagente da execução r3](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r3/fig4-multiagente-cenarios.png){ width="220" } | ![Latência por agente da execução r3](../assets/comparacao/2026-12-04-qwen2.5-1.5b-r3/fig5-latencia-por-agente.png){ width="220" } |

### 12.4. Hipóteses do projeto

1. **O RAG com política de escopo atinge as metas de recuperação: sustentada** (98,78%, 95,12% e 100%),
   idêntica ao registro anterior.
2. **Cálculo determinístico sem erro numérico: sustentada** (32/32; nenhum número inventado chega ao usuário).
3. **Acerto por campo ≥ 90% na leitura de documentos: não sustentada** no critério exato (86,0% e
   78,9%); sustentada para valores e datas.
4. **Abstenção em imagem ilegível: sustentada** (7/7).
5. **O RAG estruturado reduz a inconsistência factual frente à LLM pura: sustentada com ressalva**
   (39,1% contra 76,7%, por heurística lexical; a revisão humana destas três rodadas segue pendente em
   `audit_pending.json`).
6. **O multiagente melhora o fluxo estruturado: não sustentada** com o Qwen 1,5 B.

### 12.5. Ameaças à validade

- **Modelo pequeno.** Todas as métricas de texto vêm de um modelo de 1,5 bilhão de parâmetros, escolhido por rodar
  em qualquer máquina; um modelo maior (o Mistral de 24 B da seção 11 ou um remoto) muda os números de
  geração, não os de cálculo e recuperação.
- **Gabarito público e não cego.** Os casos e o corpus foram inspecionados ao longo das semanas; não há
  teste cego, e o risco de ajuste ao gabarito é real.
- **Heurísticas lexicais.** A inconsistência factual e a cobertura de conceitos são aproximações por
  palavras; sem revisão humana, sobrestimam e subestimam. A revisão humana destas três
  rodadas (`audit_pending.json`) não foi feita; a [auditoria da #105](#auditoria-manual-parafrase-verificada-issue-105)
  cobre 120 respostas de outras duas rodadas.
- **Poucos casos e poucas repetições.** 30 casos de texto, 20 cenários multiagente, 40 documentos e 20 cenários de
  chat; três repetições só na parte generativa. A variação entre execuções (seção 12.3) é do tamanho de
  algumas das diferenças entre abordagens.
- **Dados sintéticos.** Extratos, faturas e fotos são sintéticos, com degradações simuladas; extratos
  reais de PicPay e Mercado Pago não foram avaliados.
- **Carga da máquina.** Parte das execuções coincidiu com outras tarefas (12.1); as latências são um limite superior.
- **Código anterior ao #105.** As execuções `r1` a `r3` são do commit `1760f8f`; o #105 (paráfrase verificada e recusa explícita) entrou depois e mudou o multiagente. As métricas do multiagente com o código final estão na [seção 14](#14-semana-6-abstencao-explicita-e-parafrase-verificada) (duas rodadas por modelo); as demais abordagens e a recuperação não mudaram.
- **Sem comparação remota.** A visão remota não foi reexecutada (sem chave); vale o resultado de 27/11 da seção 11.2.

## 13. Registros reproduzíveis da recuperação e do OCR

Registros da primeira série da [#128](https://github.com/moonshinerd/trokim/issues/128), com
identificador, modelo e commit (`1760f8f`), que não podem ser reutilizados. A tabela consolidada
com todas as métricas, a média e a variação das três execuções está na [seção 12](#12-semana-7-avaliacao-final-consolidada);
aqui ficam as medições determinísticas desta série.

| Métrica | Meta | Resultado | Execução de origem | Situação |
|---|---:|---:|---|---|
| Recall@3 | ≥ 90% | 98,78% | `rag/2026-12-04-minilm-l12-v2-r1` | Atingida |
| Fundamentação da resposta extrativa | ≥ 90% | 95,12% (39/41) | `rag/2026-12-04-minilm-l12-v2-r1` | Atingida |
| Abstenção ética no RAG | 100% | 100% (20/20) | `rag/2026-12-04-minilm-l12-v2-r1` | Atingida |
| Acerto exato por campo, verificação | ≥ 90% | 77,19% (44/57) | `documents/2026-12-04-ocr-r1` | Abaixo da meta |
| Acerto exato por campo, verificação (repetição do dia) | ≥ 90% | 78,95% (45/57) | `documents/2026-12-04-ocr-final` | Abaixo da meta |
| Abstenção em imagem ilegível | 100% | 100% (7/7) | `documents/2026-12-04-ocr-r1` e `-final` | Atingida |

O RAG cobre 41 questões de recuperação e 20 de abstenção, com o mesmo avaliador, código de
recuperação, gabarito e corpus da `main` indicada. O OCR foi executado sobre 40 arquivos
sintéticos, 20 na calibração e 20 na verificação. **Duas execuções do OCR no mesmo dia deram
resultados diferentes** (calibração 47/57 e 49/57; verificação 44/57 e 45/57) com o mesmo
gabarito e os mesmos documentos; a causa não foi investigada, e as duas ficam abaixo da meta.
A abstenção reúne os sete ilegíveis dos dois conjuntos.

![Acerto por campo do OCR na reexecução de 4 de dezembro](../assets/documentos/2026-12-04-ocr-r1/campos.svg)

### Repetições e critérios de consolidação

- Execute pelo menos três rodadas independentes por configuração com geração de texto ou visão.
  Fixe modelo e versão, parâmetros, gabarito, corpus e commit da `main`. Use um `RUN` datado com
  sufixo `-r1`, `-r2` ou `-r3` por rodada. `make comparison-run` já executa os dois gabaritos de
  texto. Registre os resultados do OCR local e da recuperação como medições determinísticas.
- Calcule a média aritmética e informe o mínimo e o máximo observados por configuração, com o
  número de rodadas e os identificadores. Compare a média com a meta antes de formatar os
  percentuais. Registre falhas técnicas para que uma execução incompleta ou um erro de provedor
  não valham como evidência de acerto ou de recusa segura.
- Conte o acerto numérico sobre todos os valores esperados na resposta final do ensaio livre.
  Valores retidos ou omitidos perdem o acerto. A #128 cobra uma linha de alucinação. O critério
  operacional desta tabela é zero ocorrência confirmada, com a cobertura da revisão informada.
  A taxa confirmada de alucinação depende de revisão
  humana com denominador explícito. Se a revisão for parcial, publique a cobertura e trate a
  proporção confirmada sobre o total como limite inferior. Com cobertura parcial, zero
  confirmações deixa a meta de alucinação inconclusiva.
- Quando a [#105](https://github.com/moonshinerd/trokim/issues/105) entrar na `main`, repita os
  benchmarks cujo comportamento mudar, com novos identificadores e o novo commit.

### Ameaças à validade

- Os dados sintéticos têm uma variedade limitada de instituições, formatos e problemas de
  captura. O acerto em documentos de usuários reais ainda precisa ser medido.
- Os gabaritos têm 30 casos comparativos, 20 cenários multiagente e 40 arquivos multimodais.
  Poucos casos podem alterar a classificação e os intervalos observados descrevem essa amostra.
- O Qwen 2.5 de 1,5 B representa uma configuração local pequena. A qualidade e o tempo de
  resposta variam com o modelo, a quantização e o equipamento.
- A revisão humana histórica cobriu principalmente itens sinalizados. A revisão dos novos
  resultados precisa conferir uma amostra dos demais itens para procurar falsos negativos.
  A taxa de alucinação em uso geral e o efeito do assistente sobre a qualidade de vida permanecem
  fora do alcance destes ensaios.
