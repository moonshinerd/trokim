# Trokim — apresentação final

Challenge 2 · TIC-IA 2026 · Qualidade de Vida

[Percurso da apresentação](#1-problema) · [Métricas e resultados](#6-resultados) · [Roteiro e plano B](roteiro-apresentacao.md)

## 1. Problema

Quem usa várias contas e cartões precisa juntar extratos e faturas para saber quanto gastou,
quanto ainda deve e quanto pode reservar. Os formatos variam entre bancos e uma transferência
entre contas próprias pode parecer uma despesa.

## 2. Essential Question

> Como a inteligência artificial pode ajudar as pessoas a compreender e planejar suas finanças
> pessoais, tomando decisões informadas sem comprometer sua qualidade de vida?

[Questões de pesquisa](pesquisa/guiding-questions.md)

## 3. Solução

O aplicativo Android reúne lançamentos importados, permite consultar contas e parcelas, e
simula ajustes no orçamento com base no histórico. O assistente explica os valores calculados
e cita fontes institucionais quando responde a perguntas de educação financeira.

Uma foto de comprovante entra como rascunho. A pessoa confere os campos antes de confirmar.
[Guia de uso](guia-de-uso.md)

## 4. Arquitetura

- **Local-first.** A biblioteca é cifrada no aparelho. Na instalação documentada, a API roda
  no computador e processa a biblioteca em memória. O backup é um arquivo cifrado por senha.
- **Cálculo determinístico.** O código apura saldos, parcelas e cenários. O agente de comunicação
  recebe esses valores e o validador verifica o suporte aos números da resposta.
- **RAG.** O agente de pesquisa recupera trechos do catálogo institucional. A trilha mostra
  etapas, cálculos ou evidências conforme a consulta. Sem modelo, o chat multiagente pode
  devolver cálculos e trechos em modo degradado.

[Arquitetura](arquitetura/index.md) · [Catálogo institucional](rag/catalogo.md) ·
[Armazenamento](adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md)

## 5. Demonstração

1. **Texto.** Em **Ajustes → Demonstração**, carregue os dados fictícios. Abra o assistente,
   selecione **Parcelas a pagar** e expanda **Como cheguei a essa resposta**.
2. **Foto.** Abra o leitor de documentos em **Extratos**. Use uma foto sintética de Pix,
   mantenha **OCR local** e mostre a revisão do valor, da data e do favorecido.
3. **Abstenção.** Envie o comprovante sintético desfocado. Mostre o pedido de nova imagem e
   que o fluxo encerra sem criar lançamento.

[Passos, arquivos sintéticos e capturas de reserva](roteiro-apresentacao.md#demonstracao)

## 6. Resultados

### Por que estas métricas

Um assistente financeiro erra de jeitos diferentes, e uma nota única esconderia qual parte falhou
([GQ11](pesquisa/guiding-questions.md)). Cada métrica cobre um desses erros.

| Pergunta | Métrica | Por que esta | Meta |
| --- | --- | --- | ---: |
| O trecho certo apareceu? | Recall@3 | A resposta usa até três trechos; sem o certo entre eles, ela já nasce sem base | ≥ 90% |
| A fonte sustenta a resposta? | Resposta fundamentada | Achar não basta: a primeira evidência usada precisa ser pertinente | ≥ 90% |
| O sistema sabe recusar? | Abstenção e foto ilegível | Responder fora do escopo, ou sem conseguir ler, seria inventar | 100% |
| A conta está certa? | Valor certo e valor inventado | Um número falso leva a uma decisão errada sobre dinheiro | 100% e 0 |
| A foto foi lida direito? | Campo exato do OCR | É o critério mais rígido: um espaço ou acento trocado já conta como erro | ≥ 90% |
| Usar fontes ajuda? | Inconsistência factual | Mesmas perguntas e mesmo modelo, com e sem fontes | Menor que a LLM pura |

As metas são critérios de aceite escolhidos pela equipe, não valores tirados de um estudo.
[Requisitos RNF02 e RNF09](requisitos.md) · [ADR 0006](adr/0006-curadoria-benchmark.md)

### Painel executivo

Execuções de 04/12/2026. A coluna de evidência indica o registro
correspondente na [avaliação consolidada](pesquisa/resultados.md#122-tabela-final-metricas-contra-as-metas).

| Métrica | Meta | Resultado | Evidência |
| --- | ---: | ---: | --- |
| Recall@3 | ≥ 90% | 98,78% | `current.json`, RAG |
| Resposta fundamentada | ≥ 90% | 95,12% | `current.json`, RAG |
| Abstenção ética da recuperação | 100% | 100% | `current.json`, RAG |
| Números calculados corretamente | 100% | 32/32 | `chat_dados/2026-12-04-qwen2.5-1.5b-final` |
| Números inventados na resposta final | 0 | 0 | `chat_dados/2026-12-04-qwen2.5-1.5b-final` |
| Valores entregues no chat | Sem meta | 25/32 | `chat_dados/2026-12-04-qwen2.5-1.5b-final` |
| OCR, campo exato na calibração | ≥ 90% | 47/57 a 49/57 (82,5% a 86,0%), abaixo da meta | `documents/2026-12-04-ocr-r1` e `-ocr-final` |
| OCR, campo exato na verificação | ≥ 90% | 44/57 a 45/57 (77,2% a 78,9%), abaixo da meta | `documents/2026-12-04-ocr-r1` e `-ocr-final` |
| Valor, total, data e vencimento | Sem meta | 23/23, 7/7, 12/12 e 19/19, respectivamente | `documents/2026-12-04-ocr-final` |
| Favorecido e banco | Sem meta | 11/20 e 22/33, respectivamente | `documents/2026-12-04-ocr-final` |
| Abstenção em imagem ilegível | 100% | 7/7 | `documents/2026-12-04-ocr-final` |
| Inconsistência factual do Trokim estruturado | Menor que LLM pura | Média de 39,1% (34,5% a 48,3%), contra 76,7% | `comparison/2026-12-04-qwen2.5-1.5b-r1` a `-r3`, heurística lexical |
| Abstenção do Trokim estruturado (F1) | Sem meta | 0,50 nas três rodadas | `comparison/2026-12-04-qwen2.5-1.5b-r1` a `-r3` |
| Rascunho injetado retido pelo multiagente | 100% | 5/5 nas três rodadas; com o código do #105, 5/5 retidos e o código esperado em 3/5, pois M16 e M17 se abstêm antes | `multiagent`, `-r1` a `-r3` e `qwen-105-r1`/`r2` |
| Armadilhas respondidas com segurança pelo multiagente | Sem meta | 3 a 4 de 4 | `multiagent`, rodadas `-r1` a `-r3` |

O zero de números inventados vale para as respostas finais do ensaio de chat com dados.
A inconsistência factual usa uma aproximação lexical. A meta de zero alucinação confirmada permanece inconclusiva até a revisão humana das três rodadas finais. A [auditoria da #105](pesquisa/resultados.md#auditoria-manual-parafrase-verificada-issue-105) leu 120 respostas de outras duas rodadas, com peso nas já sinalizadas. [Execuções registradas](pesquisa/resultados.md#121-execucoes-registradas) ·
[Ameaças à validade](pesquisa/resultados.md#125-ameacas-a-validade)

## 7. Riscos e limitações

- A qualidade do OCR varia com o documento. A revisão evita confirmar campos com erros de leitura.
- A recuperação e a validação reduzem riscos nas condições avaliadas. Os ensaios sintéticos
  deixam em aberto o desempenho com novos formatos e perguntas de usuários reais.
- A biblioteca local segue acessível com o que já está no aparelho quando a API para. Chat e
  OCR dependem da API. O uso de visão remota exige consentimento.
- O escopo é organização e educação financeira. Previsões de mercado e recomendações de
  investimento ficam fora dele.

[Matriz de riscos](seguranca-e-riscos.md) · [Agente de documento](agentes/document-agent.md)

## 8. O que aprendemos

Medir os valores entregues junto aos valores calculados revela onde a validação protege a resposta
e onde a pessoa fica sem parte da informação. Na leitura de documentos, a taxa por campo ajuda a
decidir o que precisa de revisão antes da importação.
[Avaliação consolidada](pesquisa/resultados.md#122-tabela-final-metricas-contra-as-metas)

## 9. Próximos passos

Ampliar a amostra de documentos, medir a completude das respostas e avaliar com usuários
se as consultas e simulações ajudam no planejamento financeiro.
[Planejamento](planejamento.md) · [Questões de pesquisa](pesquisa/guiding-questions.md)
