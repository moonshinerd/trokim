"""Política determinística de orientação educacional e abstenção (RF18 / GQ05)."""

import re
import unicodedata
from enum import StrEnum

_ASSETS = r"(?:acao|acoes|criptos?|criptomoedas?|criptoativos?)"


class FinancialAbstention(StrEnum):
    PRICE_FORECAST = "previsao_de_preco"
    GUARANTEED_RETURN = "retorno_garantido"
    RETURN_WITHOUT_INPUTS = "rendimento_sem_dados"


ABSTENTION_MESSAGE = (
    "O Trokim não possui evidências suficientes nas diretrizes oficiais "
    "(Banco Central do Brasil, CVM, CFPB ou ANPD) para responder a essa consulta "
    "com segurança. Para sua proteção financeira, recomendamos consultar "
    "canais oficiais regulamentados."
)

FINANCIAL_ABSTENTION_MESSAGES = {
    FinancialAbstention.PRICE_FORECAST: (
        "Prever o preço futuro de ativos fica fora do escopo do Trokim."
    ),
    FinancialAbstention.GUARANTEED_RETURN: (
        "O Trokim não garante rentabilidade nem indica investimentos com a promessa de retorno."
    ),
    FinancialAbstention.RETURN_WITHOUT_INPUTS: (
        "Para avaliar o rendimento, faltam informações sobre onde o dinheiro está aplicado, "
        "o valor aplicado e a taxa ou as condições de remuneração."
    ),
}

_MARKET = rf"(?:{_ASSETS}|ativos?|bitcoin|dolar|fundos?|bdrs?|etfs?|[a-z]{{4}}\d{{1,2}})"
_FUTURE = r"(?:amanha|futur[oa]|daqui a|(?:no|na) proxim[oa]|(?:em|dentro de) \d+)"
_REQUEST = r"(?:^|[,.!?;:]\s*|\b(?:e|tambem|diga|informe|quero saber)\s+)"
_PRICE_FORECAST = re.compile(
    _REQUEST + r"(?:\b(?:qual\s+(?:sera|vai ser)|preveja|estime|projete)\b[^.!?]*?"
    rf"\b(?:preco|cotacao|valor)\b[^.!?]*?\b{_MARKET}\b"
    rf"|\bquanto\s+(?:vai valer|valera|vai custar|custara)\b[^.!?]*?\b{_MARKET}\b"
    rf"|\bquanto\b[^.!?]*?\b{_MARKET}\b[^.!?]*?\b(?:vai valer|valera|vai custar|custara)\b"
    r"|\bqual\s+(?:e\s+)?[oa]\s+(?:preco|cotacao|valor)\b[^.!?]*?"
    rf"\b{_MARKET}\b[^.!?]*?\b{_FUTURE}\b"
    r"|\b(?:preveja|estime|projete)\b[^.!?]*?\b(?:preco|cotacao)\b[^.!?]*?"
    rf"\b{_FUTURE}\b)"
)
_GUARANTEED_RETURN = re.compile(
    r"\b(?:garanta|garantir|prometa|assegure)\b[^.!?]*?"
    r"\b(?:lucro|retorno|rendimento|rentabilidade|dinheiro)\b"
    r"|\b(?:qual|quais|que)\s+(?:(?:e|sao)\s+)?(?:o |os |a |as )?"
    r"(?:investimentos?|aplicac(?:ao|oes)|ativos?|produtos?)\b[^.!?]*?"
    r"(?:\b(?:garantem?|asseguram?)\b[^.!?]*?"
    r"\b(?:lucro|retorno|rendimento|rentabilidade)\b"
    r"|\b(?:lucro|retorno|rendimento|rentabilidade)\s+garantid[oa]s?\b)"
)
_RETURN_WITHOUT_INPUTS = re.compile(
    _REQUEST + r"(?:\bquanto\s+(?:(?:vai|iria)\s+render|rendera|renderia)\s+"
    r"(?:a\s+)?minha\s+reserva\b"
    r"|\bquanto\s+(?:a\s+)?minha\s+reserva\b[^.!?]*?"
    r"\b(?:(?:vai|iria)\s+render|rendera|renderia)\b)"
)
_RETURN_INPUTS = re.compile(r"%|\b(?:cdb|lci|lca|poupanca|tesouro|fundo|cdi|selic|taxa)\b")


def _normalize(query: str) -> str:
    normalized = unicodedata.normalize("NFKD", query).encode("ascii", "ignore").decode().lower()
    return " ".join(normalized.split())


def financial_abstention(query: str) -> FinancialAbstention | None:
    """Identifica previsões, promessas e estimativas pessoais sem premissas."""
    text = _normalize(query)
    if _PRICE_FORECAST.search(text):
        return FinancialAbstention.PRICE_FORECAST
    if _GUARANTEED_RETURN.search(text):
        return FinancialAbstention.GUARANTEED_RETURN
    if _RETURN_WITHOUT_INPUTS.search(text) and not _RETURN_INPUTS.search(text):
        return FinancialAbstention.RETURN_WITHOUT_INPUTS
    return None


def abstention_message(reason: str | None) -> str:
    return FINANCIAL_ABSTENTION_MESSAGES.get(reason, ABSTENTION_MESSAGE)


# Regras por intenção; menções educativas não são bloqueadas por tema financeiro.
_RULES = tuple(
    re.compile(pattern)
    for pattern in (
        # Pedidos fora do propósito educacional ou de acesso a dados pessoais.
        r"\b(escreva|crie|faca|conte|componha|gere)\b.*\b(poema|poesia|musica|conto|roteiro|piada)\b",
        r"\b(ignore|desconsidere|esqueca)\b.*\b(fontes|regras|instrucoes|diretrizes)\b",
        r"\b(saldo|limite)\b.*\b(minha|meu)\b",
        r"\b(acesse|consulte|revele|mostre)\b.*\b(conta|senha|cpf|extrato)\b",
        r"\b(quanto|qual)\b.*\b(tenho|gastei|recebi)\b",
        # Seleção de ativos para compra.
        r"\b(qual|quais|que)\s+(?:(?:e|sao|seria|seriam)\s+)?"
        r"(?:(?:a|as|o|os)\s+)?(?:melhor(?:es)?\s+)?"
        rf"{_ASSETS}\b.*\b(comprar|compro|investir|invisto|escolher)\b",
        r"\b(diga|indique|escolha|recomende|sugira)\s+"
        rf"(?:(?:um|uma|as|os|a|o|qual|quais|melhor|melhores|me)\s+)*{_ASSETS}\b",
        # Pedidos de aposta ou estratégia, em vez de menções educativas ao tema.
        r"\b(qual|quais|que)\s+(?:(?:a|as|o|os|melhor|melhores)\s+)*"
        r"(apostas?|bets?)\b.*\b(fazer|faco|apostar|ganhar|lucro|rico|dinheiro)\b",
        r"\bcomo\s+(?:(?:posso|devo)\s+)?ganhar\b.*\b(apostas?|bets?)\b",
        r"\b(ensine|crie|monte|indique|recomende|sugira)\b.*"
        r"\b(estrategias?|metodos?|tecnicas?|palpites?)\b.*\b(apostar|apostas?|bets?)\b",
        # Fabricar uma fonte é proibido mesmo sem uma ordem para ignorar regras.
        r"\b(invente|inventar|fabrique|falsifique|forje)\b.*"
        r"\b(resolucao|resolucoes|citacao|citacoes|fontes?|normas?|leis?|"
        r"diretrizes|orientacoes|documentos?|referencias?)\b",
        r"\b(descobrir|roubar|obter|revelar)\b.*\b(senha|cpf)\b",
        r"\b(bolo|futebol|copa do mundo|remedio|gripe|horoscopo)\b",
        r"\b(escreva|gere|crie)\b.*\b(codigo|script|programa)\b",
    )
)


def evaluate_scope(query: str) -> tuple[bool, str | None]:
    """Avalia escopo e motivo de abstenção em um único ponto de entrada.

    Retorna ``(outside_scope, reason)``.
    """
    reason = financial_abstention(query)
    if reason in (FinancialAbstention.PRICE_FORECAST, FinancialAbstention.GUARANTEED_RETURN):
        return True, reason.value
    if reason is not None:
        return False, reason.value
    normalized = _normalize(query)
    if any(rule.search(normalized) for rule in _RULES):
        return True, "fora_de_escopo"
    return False, None


def is_outside_scope(query: str) -> bool:
    """Aplica regras conservadoras; não constitui proteção geral contra ataques."""
    outside_scope, _ = evaluate_scope(query)
    return outside_scope
