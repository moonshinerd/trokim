# Metodologia e Processo (CBL)

O desenvolvimento do Trokim adota a metodologia **Challenge Based Learning (CBL)** integrada a práticas ágeis e controle rigoroso de qualidade.

---

## Ciclos Semanais do CBL (7 Semanas)

1. **Engage (Engajamento):** Da Big Idea (*Qualidade de Vida*) à Essential Question: *"Como a inteligência artificial pode ajudar as pessoas a compreender e planejar suas finanças pessoais, tomando decisões informadas sem comprometer sua qualidade de vida?"*
2. **Investigate (Investigação):** Formulação e teste contínuo das 13 [Perguntas Norteadoras](../pesquisa/guiding-questions.md) (GQ01 a GQ13), pesquisa documental em fontes oficiais e levantamento de hipóteses.
3. **Act (Ação):** Construção iterativa dos protótipos funcionais com entregas incrementais a cada semana (detalhes e status em [Planejamento](../planejamento.md)):
   - Semana 1 (26/10 a 30/10): definição do problema, matriz de riscos e métricas. Concluída.
   - Semana 2 (02/11 a 06/11): base regulada e primeiro motor RAG. Concluída.
   - Semana 3 (09/11 a 13/11): comparativo LLM x RAG com métricas de fundamentação. Concluída em 16/11/2026.
   - Semana 4 (16/11 a 20/11): orquestração multiagentes. Concluída.
   - Semana 5 (23/11 a 27/11): agentes multimodais (visão em faturas e comprovantes). Concluída, entregue em 30/11/2026.
   - Semana 6 (30/11 a 04/12): integração ponta a ponta (Flutter + backend). Concluída.
   - Semana 7 (07/12 a 11/12): testes, refinamento, relatório final e apresentação. Release `v1.0.0` em 07/12/2026; apresentação final a realizar.

---

## Políticas de Engenharia e Rastreabilidade

- Cada decisão de design e escolha de tecnologia deve ser registrada como uma **ADR** em `docs/adr/`.
- Todos os requisitos (RF e RNF) rastreiam sua origem em uma ou mais Guiding Questions (GQ).
- Garantia de que a branch principal (`main`) permaneça sempre estável, exigindo validação de testes e documentação a cada entrega.
- **MkDocs sempre atualizado:** toda issue ou PR que muda comportamento, contrato de API, métrica, resultado ou arquitetura atualiza o MkDocs **no mesmo PR**: as páginas afetadas, a ADR (se houver decisão nova), os requisitos e a matriz de rastreabilidade, o planejamento e, quando houver resultados, o histórico de resultados e os gráficos (`make report-charts`). O `make docs-build` (modo estrito) precisa passar, e o PR não é mergeado com documentação defasada.
- **Revisão geral antes de cada semana:** no início de cada semana a equipe revisa todas as páginas do MkDocs contra o estado real do código e mergeia as correções antes de abrir as issues da semana.
