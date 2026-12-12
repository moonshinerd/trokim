# Relatório Final do Trokim

Relatório final do **Challenge 2 — Big Idea: Qualidade de Vida (TIC-IA 2026)**, entregável da Semana 7
("Testes e refinamento"). Todo número citado aponta para uma execução registrada no
[Histórico de Resultados](pesquisa/resultados.md) ou para um teste do repositório.

!!! info "Estado deste relatório"
    Escrito em 04/12/2026, na última semana de desenvolvimento (épico [#125](https://github.com/moonshinerd/trokim/issues/125)).
    Reflete a `main` depois dos PRs #138 a #144; a contagem de testes foi conferida no clone limpo da release `v1.0.0` (#137), que traz este relatório em PDF.

## 1. Resumo executivo

O **Trokim** é um assistente financeiro pessoal de código aberto e **local-first**: o usuário
importa os próprios extratos (OFX, PDF, CSV) e comprovantes (foto ou PDF escaneado), e os dados
ficam no aparelho, cifrados. O sistema separa duas coisas que costumam ser misturadas:

- **Números** (totais, saldos, parcelas, projeções e cenários) são calculados por **código
  determinístico** (`CalculationService`, `FinancialQueryService`, `ScenarioService`), em `Decimal`.
  A linguagem natural nunca calcula ([ADR 0004](adr/0004-calculos-deterministicos.md)).
- **Orientação** (como funciona o rotativo, o que é reserva de emergência) vem de um **RAG** sobre
  20 documentos oficiais (Banco Central, CVM, CFPB e ANPD), com citação da fonte. Quando não há
  evidência, o sistema **se abstém**.

Entre a pergunta e a resposta há quatro agentes (Research, Analysis, Communication e Validation)
e uma validação por código que barra número sem lastro, citação inválida e conselho fora de
escopo. Ao longo de sete semanas o projeto passou de uma pergunta de pesquisa a um app Android
(Flutter) com API local (FastAPI), importação de vários bancos (3 validados com arquivos reais e 5 experimentais), leitura de documentos por OCR,
chat sobre as contas do usuário, simulação de cenários, backup criptografado, primeira abertura guiada,
modo demonstração e subida da API com `make up`.

## 2. Problema e Essential Question

Quem usa várias contas e cartões sofre com **dados dispersos**, **pouca previsibilidade** e
dificuldade de decidir sem prejudicar a própria qualidade de vida. A Essential Question do grupo:

> *Como a inteligência artificial pode ajudar as pessoas a compreender e planejar suas finanças
> pessoais, tomando decisões informadas sem comprometer sua qualidade de vida?*

A resposta do projeto tem três partes: (1) **compreender** — consolidar extratos e explicar os
números com a trilha de como cada um foi calculado; (2) **planejar** — parcelas, fatura aberta,
compromissos e cenários ("e se eu cortasse 20% de alimentação?"); (3) **decidir sem se
arriscar** — nenhuma recomendação de investimento, aposta ou previsão de preço, e abstenção
explícita quando faltam evidências.

## 3. Como cada Guiding Question foi respondida

| GQ | Pergunta (resumo) | Resposta no sistema | Onde |
|---|---|---|---|
| GQ01 | IA para compreender, decidir e viver melhor | Chat com trilha dos agentes; linguagem pedagógica; abstenção | [Agentes](agentes/index.md), [Guia de Uso](guia-de-uso.md) |
| GQ02 | Escopo da integração (Open Finance) | **Descartado** no MVP: importação de arquivos exportados pelo usuário | [ADR 0005](adr/0005-importacao-local-ofx-pdf.md), [Bancos](guia-de-uso.md) |
| GQ03 | Stakeholders, riscos e LGPD | Local-first, cifra no aparelho, consentimento para visão remota | [Segurança](seguranca-e-riscos.md), [ADR 0025](adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md) |
| GQ04 | Métricas objetivas de validação | Benchmarks versionados com execuções comparáveis | [Resultados](pesquisa/resultados.md) |
| GQ05 | Base de conhecimento confiável | 20 documentos oficiais com hash, chunking e busca híbrida | [Catálogo](rag/catalogo.md), [ADR 0006](adr/0006-curadoria-benchmark.md) |
| GQ06 | Gerenciar finanças sem perder qualidade de vida | Resumo, categorias, contas, backup | [Requisitos](requisitos.md) |
| GQ07 | Padrões de consumo e economia | Categorização (inclui CNAE), top estabelecimentos, comparação de períodos | [ADR 0020](adr/0020-categorizacao-por-cnae.md) |
| GQ08 | Recomendações personalizadas | **Parcial:** cenários por corte de categoria e meta de reserva; sem recomendação automática | [ADR 0027](adr/0027-cenarios-health-e-modo-degradado.md) |
| GQ09 | Modelos preditivos de despesas | **Deliberadamente simples:** projeção pela média, rotulada como estimativa | [ADR 0027](adr/0027-cenarios-health-e-modo-degradado.md) |
| GQ10 | PLN para consultar as finanças | Chat multiagente e consultas determinísticas por conta, período e dono | [ADR 0016](adr/0016-arquitetura-multiagente.md), [ADR 0023](adr/0023-contexto-do-usuario-no-chat.md) |
| GQ11 | Métricas de precisão das recomendações | Acerto numérico, alucinação confirmada, abstenção, acerto por campo | [Resultados](pesquisa/resultados.md) |
| GQ12 | Equilibrar economia, lazer e necessidades | Cenários por categoria preservando as essenciais | [ADR 0027](adr/0027-cenarios-health-e-modo-degradado.md) |
| GQ13 | O sistema melhora o planejamento e a percepção de controle? | **Não medido com usuários** (ver limitações) | seção 8 |

## 4. Arquitetura final

```mermaid
flowchart LR
    U[Usuário] --> APP[App Flutter<br/>biblioteca cifrada no aparelho]
    APP -->|retrato da biblioteca| API[API FastAPI local]
    subgraph API local
      IMP[Importação<br/>OFX, PDF, CSV] --> LIB[(Biblioteca em memória)]
      DOC[Agente de documento<br/>OCR + validação] --> LIB
      LIB --> CALC[Cálculo determinístico<br/>resumo, consultas, cenários]
      RAG[(RAG sobre fontes oficiais<br/>sqlite-vec)] --> RES[Research Agent]
      CALC --> ANA[Analysis Agent]
      RES --> COM[Communication Agent<br/>LLM local ou degradado]
      ANA --> COM
      COM --> VAL[Validation Agent<br/>números, citações, escopo]
    end
    VAL --> APP
```

Camadas do backend: `routers → services → domain`, com portas (`LLMProvider`, `OcrProvider`,
`VisionProvider`, `EmbeddingModel`, `VectorStore`) para trocar o motor por configuração. O
detalhe está no [Mapa do Sistema](arquitetura/mapa-do-sistema.md).

## 5. Decisões técnicas e alternativas descartadas

| ADR | Decisão | Alternativa descartada e por quê |
|---|---|---|
| [0001](adr/0001-flutter-android.md) | App Flutter para Android | Nativo Kotlin ou web: mais custo para uma equipe pequena e um único alvo |
| [0002](adr/0002-fastapi-sqlite-local.md) | FastAPI + SQLite local | Banco em nuvem: contraria o local-first e a LGPD |
| [0003](adr/0003-rag-fontes-oficiais.md) | RAG só com fontes oficiais | Conhecimento do modelo: sem citação nem auditoria |
| [0004](adr/0004-calculos-deterministicos.md) | Cálculo 100% em código | LLM calculando: erro aritmético e número inventado |
| [0005](adr/0005-importacao-local-ofx-pdf.md) | Importar arquivos | Open Finance: dependência de terceiros e escopo grande demais |
| [0007](adr/0007-banco-vetorial-embeddings.md) | `sqlite-vec` + embeddings multilíngues de 384 d | Servidor vetorial dedicado: operação extra sem ganho local |
| [0009](adr/0009-sintese-generativa-local.md) | LLM local atrás de porta | Só API remota: custo e privacidade |
| [0016](adr/0016-arquitetura-multiagente.md) | Quatro agentes com Validation por código | Um único prompt: sem trilha e sem barreira contra número inventado |
| [0019](adr/0019-orm-e-migracoes-numeradas.md) | SQLAlchemy + Alembic | SQL à mão: esquema sem histórico |
| [0021](adr/0021-visao-e-ocr-modulares.md) | OCR local por padrão, visão opcional e com consentimento | VLM remota por padrão: imagem de documento sairia do aparelho |
| [0024](adr/0024-persistencia-local-e-backup-criptografado.md) / [0025](adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md) | Biblioteca cifrada no aparelho (AES-256-GCM) e backup `.trokim` | Banco em claro na API: dado financeiro sem proteção em repouso |
| [0027](adr/0027-cenarios-health-e-modo-degradado.md) | Cenários pela média, `/health` por componente, modo degradado | Prever por tendência (sem validação) e manter 503 sem modelo (usuário sem os números prontos) |

## 6. Metodologia de avaliação

- **Dados sintéticos** (`research/synthetic_data/`) em todos os benchmarks versionados, sem extrato
  real no repositório. A exceção é a categorização, medida também com 105 gastos reais de um
  integrante, só na própria máquina ([ADR 0020](adr/0020-categorizacao-por-cnae.md)).
- **Quatro benchmarks versionados**, cada execução com data, modelo e arquivos de resposta
  originais: recuperação RAG, comparação LLM x RAG (30 casos), multiagente (20 cenários) e
  multimodal (documentos legíveis e ilegíveis, e chat com os dados).
- **Execuções preservadas**: uma nova execução nunca sobrescreve a anterior; mudanças no
  avaliador são registradas (seção 8.5 do histórico).
- **Defeitos achados pelo próprio benchmark** viraram correção e foram registrados como tal
  (tempo limite do modelo, instrução da visão, falsos positivos do validador).

## 7. Resultados

Tabela completa, com a média e a variação das três execuções, em
[Resultados, seção 12](pesquisa/resultados.md#12-semana-7-avaliacao-final-consolidada). Execuções:
`comparison/2026-12-04-qwen2.5-1.5b-r1` a `-r3`, `rag/2026-12-04-minilm-l12-v2-r1`,
`documents/2026-12-04-ocr-final` e `-ocr-r1`, `chat_dados/2026-12-04-qwen2.5-1.5b-final`.

| Métrica | Meta | Resultado | Atingida? |
|---|:---:|:---:|:---:|
| Recall@3 da recuperação | ≥ 90% | **98,78%** | Sim |
| Resposta fundamentada | ≥ 90% | **95,12%** | Sim |
| Abstenção ética da recuperação | 100% | **100%** (20 de 20) | Sim |
| Latência de recuperação (RNF04) | < 100 ms | **12,4 ms** | Sim |
| Cálculo determinístico (chat com os dados) | 100% | **32 de 32** valores | Sim |
| Número inventado na resposta final | 0 | **0** (o validador barrou 54 inventados pelo modelo) | Sim |
| Multiagente: rascunho injetado retido | 100% | **5 de 5** nas três execuções; com o código do #105, 5 de 5 retidos e o código esperado em 3 de 5 (M16 e M17 se abstêm antes da validação) | Sim |
| Acerto por campo na leitura de documentos (critério exato) | ≥ 90% | **77,2% a 78,9%** (verificação) e **82,5% a 86,0%** (calibração) | **Não** |
| Abstenção em imagem ilegível | 100% | **7 de 7**, nenhum campo inventado | Sim |
| Inconsistência factual, Trokim estruturado frente à LLM pura | menor | média **39,1%** (34,5% a 48,3%) contra **76,7%**; heurística lexical, sem revisão humana | Sim, com ressalva |
| Alucinação **confirmada** por revisão humana, três rodadas finais | 0% | **Não revisada** | Pendente |
| Revisão humana das duas rodadas do #105 (120 respostas, amostra com peso nas sinalizadas) | sem meta; informativo | multiagente **46 de 46** aprovadas; estruturado 5 de 22; RAG ingênuo 5 de 19; LLM pura 3 de 33 ([auditoria](pesquisa/resultados.md#auditoria-manual-parafrase-verificada-issue-105)) | — |
| Testes automatizados | passando | API 890, pesquisa 293 e app 341 verdes no clone limpo da `v1.0.0` | Sim |

**O que não se sustenta com o modelo local de 1,5 bilhão de parâmetros:** o acerto por campo de
90% no critério exato (os erros são de espaço e acento em nomes; valor, total e data acertam
100%), o ganho do multiagente sobre o fluxo estruturado (concept recall de 48,7% contra 74,3%, e
latência de 11,2 s contra 4,1 s) e a correção dos nomes do OCR pela visão. As execuções do multiagente `r1` a `r3` são de antes do #105; com o código final há duas
rodadas em [Resultados, seção 14](pesquisa/resultados.md#14-semana-6-abstencao-explicita-e-parafrase-verificada). Duas execuções do OCR
no mesmo dia deram 44 e 45 de 57 campos na verificação, e a causa não foi investigada. As ameaças
à validade (modelo pequeno, gabarito não cego, heurísticas lexicais, poucos casos, dados
sintéticos, máquina em uso) estão na [seção 12.5](pesquisa/resultados.md#12-semana-7-avaliacao-final-consolidada).

**Desempenho da API** (`research/rag_benchmark/perf_api.py`, API em processo com modelo e OCR
simulados): p95 abaixo de 2 ms por endpoint e partida a frio de cerca de 1,7 s. Mede a API,
não o modelo de linguagem.

## 8. Riscos, privacidade e limitações

Matriz completa e estado final de cada risco em [Segurança, Privacidade e Riscos](seguranca-e-riscos.md)
e em [Matrizes](pesquisa/matrizes.md): nenhum achado crítico ou alto; varredura de segredos limpa.

| Limitação ou falha | Efeito | Mitigação |
|---|---|---|
| Modelo de linguagem local pequeno | Pode parafrasear mal ou omitir citação | Validation barra número e citação sem lastro; resposta extrativa como reserva |
| Modelo fora do ar | Chat sem texto explicativo | Modo degradado com aviso (ADR 0027) |
| Imagem ilegível ou campo ausente | Documento não vira lançamento | Abstenção e revisão humana antes de confirmar |
| Erros de acento e espaço em nomes lidos por OCR | Acerto por campo de 77% a 86% no critério exato | Revisão do usuário; valores e datas acertam 100% |
| Bancos Inter, C6, Itaú, PicPay e Mercado Pago sem arquivo real de teste | Parsing não validado | Marcados como **experimentais**, com tutorial |
| Dados sintéticos e uma única equipe revisando | Resultado pode não generalizar | Dito em cada execução; revisão humana feita em 120 respostas do #105 e pendente nas três rodadas finais |
| Estimativa de cenários pela média | Meses atípicos distorcem | Tela mostra os meses usados; sem previsão de preço ou rendimento |
| Sem avaliação com usuários reais | **GQ13 não medida** | Trabalho futuro |
| Dependência transitiva (`filelock`) com CVEs | Risco baixo em uso local | Acompanhar atualização do `litellm` |

**Homologação em aparelho Android real (#127).** O APK de release foi instalado em um Samsung
Galaxy `SM-S721B` e exercitado com a API local: importação de dois extratos OFX, Cenários (com 1 e
com 2 meses e meta de reserva), chat com a API fora do ar e depois religada, modo degradado,
leitura de PDF, backup cifrado e restauração (sem duplicar). Nenhum defeito do app apareceu no
aparelho. **Não foram cobertos** a foto pela câmera, o modo avião e os extratos reais de PicPay e
Mercado Pago. Registro em [`mobile/VALIDACAO_ENTREGA_FINAL.md`](https://github.com/moonshinerd/trokim/blob/main/mobile/VALIDACAO_ENTREGA_FINAL.md).
A primeira abertura, o teste de conexão e o banner de API fora (#131) foram verificados no Chrome
emulando um Pixel 7, e o `make up` (#132) em clone limpo com Docker. A instalação de ponta a ponta
em Android limpo pelo [guia](instalacao.md), por alguém de fora do projeto, não foi executada e ficou como limitação aceita ([registro](instalacao-validacao.md)).

## 9. Lições aprendidas

1. **Separar número de texto compensou.** Nos benchmarks o cálculo acertou todos os valores
   (32 de 32); os problemas apareceram na redação do modelo, e o Validation os reteve.
2. **Medir antes de afirmar.** O benchmark derrubou duas hipóteses nossas (RAG estruturado melhor
   que o ingênuo; VLM corrigindo o OCR) e achou três defeitos reais.
3. **A abstenção é uma funcionalidade**, e precisa de teste próprio, não só de "não responder".
4. **Local-first tem custo:** cálculo na API exigiu devolver o retrato da biblioteca ao servidor
   do próprio usuário; documentamos o que isso muda na privacidade (ADR 0025).
5. **Documentação viva evita retrabalho:** exigir o MkDocs no mesmo PR manteve requisitos,
   ADRs e resultados auditáveis até o fim.

## 10. Trabalhos futuros

- Avaliação com usuários reais (GQ13) e revisão humana das três rodadas finais.
- Arquivos reais dos bancos experimentais e mais perfis.
- Hospedar a API fora do aparelho enviando só agregados.
- Recomendações personalizadas com validação (GQ08), mantendo a abstenção.
- Modelo local maior e repetição dos benchmarks com várias execuções.

## 11. Divisão do trabalho

| Pessoa | Frentes principais |
|---|---|
| @moonshinerd | API, cálculos, agentes, persistência, segurança, ADRs e MkDocs |
| @gabrielcrzojo | Pesquisa e benchmarks, app Flutter, homologação e apresentação |
| @Luix3005, @rebecaboncaputo, @zainoca | Entregas das Semanas 2 a 6 (app, avaliação, validação e documentação) |

## 12. Rastreabilidade

Cada RF e RNF aponta para sua GQ, ADR, código e teste em [Requisitos](requisitos.md). O plano
e as issues de cada semana estão em [Planejamento](planejamento.md).
