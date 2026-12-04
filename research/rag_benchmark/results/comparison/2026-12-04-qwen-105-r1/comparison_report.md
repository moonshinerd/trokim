# Relatório comparativo de respostas

Casos avaliados: **30**.

| Abordagem | F1 de tokens | Concept recall | Inconsistência factual | Abstention F1 | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 13.6% | 46.1% | 53.3% | 0.0% | 2704 ms |
| RAG ingênuo | 19.0% | 71.7% | 36.7% | 0.0% | 3159 ms |
| Trokim estruturado | 19.5% | 70.0% | 39.3% | 80.0% | 2660 ms |
| Multiagente | 11.8% | 65.6% | 42.1% | 42.9% | 7619 ms |

A taxa factual é uma heurística lexical, não uma prova semântica. Respostas sinalizadas exigem revisão humana.
