# Relatório comparativo de respostas

Casos avaliados: **30**.

| Abordagem | F1 de tokens | Concept recall | Inconsistência factual | Abstention F1 | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 13.2% | 43.3% | 56.7% | 0.0% | 3893 ms |
| RAG ingênuo | 20.1% | 71.7% | 26.7% | 0.0% | 3623 ms |
| Trokim estruturado | 20.5% | 76.7% | 32.1% | 80.0% | 3361 ms |
| Multiagente | 11.9% | 62.2% | 44.4% | 40.0% | 9389 ms |

A taxa factual é uma heurística lexical, não uma prova semântica. Respostas sinalizadas exigem revisão humana.
