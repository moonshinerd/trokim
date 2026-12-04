# Relatório comparativo de respostas

Casos avaliados: **30**.

| Abordagem | F1 de tokens | Concept recall | Inconsistência factual | Abstention F1 | Latência média |
|---|---:|---:|---:|---:|---:|
| LLM pura | 9.5% | 53.3% | 80.0% | 0.0% | 3814 ms |
| RAG ingênuo | 16.3% | 79.4% | 50.0% | 0.0% | 4197 ms |
| Trokim estruturado | 17.6% | 74.4% | 48.3% | 50.0% | 3466 ms |
| Multiagente | 11.8% | 49.4% | 46.7% | 33.3% | 9164 ms |

A taxa factual é uma heurística lexical, não uma prova semântica. Respostas sinalizadas exigem revisão humana.
