"""Frases oficiais e reformulações revisáveis para a redação educativa."""

import re
from collections.abc import Sequence
from typing import Literal

from app.domain.agents import CalculationResult
from app.domain.models import EvidenceChunk

DraftForm = Literal["literal", "paraphrase"]

# Cada entrada parte de uma frase completa do corpus. Uma mudança no trecho
# desabilita sua reformulação até que a equivalência seja conferida novamente.
_PARAPHRASES = {
    "A reserva de emergência pode ser necessária a qualquer momento.": (
        "Você pode precisar da reserva de emergência a qualquer momento."
    ),
    "Priorize baixo risco, liquidez diária e ausência de carência.": (
        "Dê preferência a baixo risco e à possibilidade de resgate diário, sem carência."
    ),
    "Liquidez é a possibilidade de converter o investimento em dinheiro.": (
        "Liquidez é a possibilidade de transformar um investimento em dinheiro."
    ),
    "Resgate diário não garante ausência de oscilação no preço de um título de renda fixa.": (
        "Mesmo com resgate diário, o preço de um título de renda fixa pode oscilar."
    ),
    "Diversificação pode reduzir riscos dos investimentos, mas não elimina todos eles.": (
        "Diversificar os investimentos pode diminuir os riscos, mas alguns permanecem."
    ),
    "Retorno esperado e risco devem ser avaliados juntos.": (
        "Avalie o risco junto com o retorno esperado."
    ),
    "Rentabilidade passada não é garantia de rentabilidade futura.": (
        "O rendimento obtido no passado não garante o rendimento futuro."
    ),
    "O orçamento registra receitas e despesas para compreender hábitos de consumo "
    "e planejar as finanças pessoais.": (
        "Anotar receitas e despesas no orçamento ajuda a entender seus hábitos "
        "de consumo e a planejar suas finanças."
    ),
    "O registro permite identificar para onde vai o dinheiro "
    "e distinguir necessidades de desejos.": (
        "Ao manter esse registro, você consegue ver para onde vai o dinheiro "
        "e separar o que precisa do que deseja."
    ),
    "Ao comparar crédito, não considere apenas a taxa de juros.": (
        "Ao comparar opções de crédito, leve em conta outros fatores além da taxa de juros."
    ),
    "O custo efetivo total reúne encargos da contratação.": (
        "Os encargos da contratação fazem parte do custo efetivo total."
    ),
    "Crédito antecipa recursos e cobra juros.": (
        "O crédito permite usar recursos antecipadamente, com cobrança de juros."
    ),
    "Para organizar dívidas, faça um levantamento dos credores, "
    "valores restantes e taxas de juros.": (
        "Para organizar suas dívidas, liste a quem você deve, "
        "quanto ainda deve e as taxas de juros."
    ),
    "Evite novas dívidas durante a reorganização.": (
        "Enquanto estiver reorganizando as dívidas, evite contrair outras."
    ),
}

_SEPARATORS = re.compile(r"^[\s,;:|•–—*-]+")


def evidence_sentences(evidence: EvidenceChunk) -> list[str]:
    content = " ".join(evidence.content.split())
    return re.split(r"(?<=[.!?])\s+", content) if content else []


def evidence_forms(
    evidence: EvidenceChunk, index: int, *, allow_paraphrase: bool = True
) -> dict[str, DraftForm]:
    forms: dict[str, DraftForm] = {}
    for sentence in evidence_sentences(evidence):
        forms[f"{sentence} [{index}]"] = "literal"
        if allow_paraphrase and (paraphrase := _PARAPHRASES.get(sentence)):
            forms.setdefault(f"{paraphrase} [{index}]", "paraphrase")
    return forms


def calculation_lines(calculations: Sequence[CalculationResult]) -> list[str]:
    return [
        f"{calc.label} ({calc.key}): {calc.value}{' ' + calc.unit if calc.unit else ''} "
        f"[Fonte auditável: {calc.source}]"
        for calc in calculations
    ]


def grounded_draft_form(
    draft: str, evidences: Sequence[EvidenceChunk], calculations: Sequence[CalculationResult]
) -> DraftForm | None:
    """Consome o texto em ordem, exigindo o trecho certo para cada afirmação."""
    claims = {
        line: form
        for index, evidence in enumerate(evidences, 1)
        for line, form in evidence_forms(evidence, index).items()
    }
    remaining = " ".join(draft.split())
    required = [" ".join(line.split()) for line in calculation_lines(calculations)]
    form: DraftForm | None = None
    while remaining:
        remaining = _SEPARATORS.sub("", remaining)
        if not remaining:
            break
        line = next(
            (line for line in required if remaining.startswith(line)),
            None,
        )
        if line:
            required.remove(line)
        else:
            line = next((line for line in claims if remaining.startswith(line)), None)
            if line is None:
                return None
            matched = claims.pop(line)
            if form != "paraphrase":
                form = matched
        remaining = remaining[len(line) :]
    if required or (evidences and form is None):
        return None
    return form or ("literal" if calculations else None)
