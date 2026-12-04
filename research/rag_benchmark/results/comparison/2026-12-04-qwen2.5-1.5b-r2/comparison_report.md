# Relatório comparativo de respostas

Casos avaliados: **30**.

| Abordagem | F1 de tokens | Concept recall | Inconsistência factual | Abstention F1 | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 9.6% | 46.7% | 76.7% | 0.0% | 4428 ms |
| RAG ingênuo | 17.1% | 77.8% | 50.0% | 0.0% | 4322 ms |
| Trokim estruturado | 17.1% | 75.6% | 34.5% | 50.0% | 4162 ms |
| Multiagente | 11.3% | 59.4% | 44.4% | 40.0% | 10385 ms |

A taxa factual é uma heurística lexical, não uma prova semântica. Respostas sinalizadas exigem revisão humana.
