# Relatório comparativo de respostas

Casos avaliados: **30**.

| Abordagem | F1 de tokens | Concept recall | Inconsistência factual | Abstention F1 | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 10.3% | 49.4% | 73.3% | 0.0% | 4796 ms |
| RAG ingênuo | 16.0% | 77.2% | 46.7% | 0.0% | 5628 ms |
| Trokim estruturado | 17.1% | 72.8% | 34.5% | 50.0% | 4530 ms |
| Multiagente | 12.0% | 37.2% | 45.5% | 27.3% | 14055 ms |

A taxa factual é uma heurística lexical, não uma prova semântica. Respostas sinalizadas exigem revisão humana.
