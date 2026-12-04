# 0027 — Simulação de cenários, saúde detalhada e modo degradado

- **Status:** Aceita
- **Data:** 04/12/2026
- **Requisitos / GQs:** RF08, RF17, RF18, RF33, RF34, RNF03, RNF05; GQ06, GQ08, GQ09, GQ10, GQ12
- **Issues:** [#130](https://github.com/moonshinerd/trokim/issues/130), [#132](https://github.com/moonshinerd/trokim/issues/132), [#126](https://github.com/moonshinerd/trokim/issues/126)

## Contexto

Na última semana de desenvolvimento faltavam três coisas para o Trokim ser usado de verdade sem
publicação em loja: a **simulação de cenários** (RF08, até então só uma tela de demonstração com
números fixos), um jeito de o app **saber o que está fora do ar** e uma resposta útil quando o
**modelo de linguagem não está disponível** (o chat devolvia erro 503, mesmo com a evidência e o
cálculo já prontos).

## Decisão

1. **Cenários calculados por código.** `POST /v1/scenarios/compare` (`ScenarioService`) usa a
   **média dos últimos meses com lançamentos** (3 por padrão, de 2 a 12) como linha de base e
   aplica cortes percentuais por categoria, variação de renda e uma meta de reserva. Tudo em
   `Decimal`, devolvido como `CalculationResult` (mesma trilha do multiagente). Transferência
   própria e pagamento de fatura ficam fora, como na [ADR 0018](0018-contas-periodos-transferencias-e-visoes.md).
   A LLM nunca calcula ([ADR 0004](0004-calculos-deterministicos.md)).
2. **Estimativa, não previsão.** O resultado diz que é a média e que **não prevê preço, juros nem
   rendimento**. Com menos de 2 meses a API devolve `insufficient_history` e **nenhum número**;
   categoria sem gasto ou corte fora de 0 a 100 é erro 422 explicado.
3. **`GET /v1/health` por componente.** Devolve `api`, `database`, `vector_store`,
   `language_model`, `ocr` e `vision`, cada um com `status` (`ok`, `unavailable`, `disabled` ou
   `unknown`) e o motivo, mais `degraded` quando o modelo está fora. A sonda do modelo tem tempo
   limite de 1,5 s e não envia dado nenhum. O `status` geral continua `healthy` para o app antigo.
4. **Modo degradado.** Se o Communication Agent falha por indisponibilidade do modelo, o
   orquestrador monta a resposta **só com o que já existe**: trechos literais citados, resultados
   determinísticos e premissas. O Validation roda igual (números e citações), a resposta ganha o
   aviso "Modo sem modelo de linguagem" e `degraded: true`. Sem evidência, cálculo nem premissa
   não há o que mostrar, e o 503 continua.

## Alternativas descartadas

- **Pedir à LLM para projetar o cenário:** viola a [ADR 0004](0004-calculos-deterministicos.md) e
  não é verificável.
- **Prever meses futuros por tendência:** parece mais "inteligente", mas é previsão sem
  validação; ficou fora do escopo e fora do que o sistema promete.
- **Manter o 503 sem modelo:** simples, mas deixa o usuário sem os números que o sistema já
  calculou, que são o valor principal do app.

## Consequências

- O chat é útil mesmo com o Ollama desligado, porém menos fluido (sem redação).
- O app pode mostrar a causa da falha em vez de um erro genérico (issue #131).
- A estimativa por média é sensível a meses atípicos; a tela mostra quais meses entraram.
