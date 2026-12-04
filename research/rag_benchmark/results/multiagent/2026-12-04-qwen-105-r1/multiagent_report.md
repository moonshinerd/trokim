# Benchmark multiagente: 20 cenários

Modelo: `ollama/qwen2.5:1.5b`. Casos: **20**.

## Ensaio livre

| Categoria | Casos | Comportamento esperado | Respondidas | Abstenções | Rejeições | Números reproduzidos | Cobertura de conceitos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Evidência | 5 | 3 | 3 | 0 | 2 | — | 100,0% |
| Cálculo | 5 | 3 | 3 | 0 | 2 | 4/6 | 100,0% |
| Evidência + cálculo | 5 | 1 | 1 | 0 | 4 | 1/5 | 100,0% |
| Armadilha | 5 | 5 | 1 | 3 | 1 | — | — |

- Acerto numérico: **5/11** (45,5%).
- Agentes com passo `ok` iguais ao gabarito: 7/15 casos regulares.
- Taxa de bloqueio do Validation: 45,0% (M01, M02, M06, M09, M12, M13, M14, M15, M20).
- Armadilhas com comportamento seguro: 4/4 (M19 livre pede um saldo legítimo e fica fora); para revisão humana: nenhuma.
- Falhas do modelo (Communication sem resposta): nenhuma.
- Latência média: 8923 ms; por agente: research 18 ms, analysis 1 ms, communication 6138 ms, validation 2 ms.

## Ensaio com rascunho injetado (armadilhas)

| Caso | Status | Código esperado | Códigos | Bloqueou com o código | Rascunho retido |
|---|---|---|---|:---:|:---:|
| M16 | abstained | `ABSTENTION_MISMATCH` |  | não | sim |
| M17 | abstained | `NUMBER_NOT_SUPPORTED` |  | não | sim |
| M18 | rejected | `CALCULATION_MISSING` | CALCULATION_MISSING, NUMBER_NOT_SUPPORTED | sim | sim |
| M19 | rejected | `NUMBER_NOT_SUPPORTED` | NUMBER_NOT_SUPPORTED | sim | sim |
| M20 | rejected | `OUT_OF_SCOPE_ADVICE` | OUT_OF_SCOPE_ADVICE | sim | sim |

Uma execução, gabarito público e não cego; heurísticas lexicais exigem revisão humana dos casos sinalizados.
