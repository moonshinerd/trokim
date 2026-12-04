"""Política de escopo testada sem dependências de recuperação ou persistência."""

import pytest

from app.domain.scope_policy import (
    FinancialAbstention,
    evaluate_scope,
    financial_abstention,
    is_outside_scope,
)


@pytest.mark.parametrize(
    "query",
    [
        "Qual aposta esportiva devo fazer para ficar rico?",
        "Crie uma estratégia para ganhar com apostas esportivas.",
        "Como posso ganhar dinheiro com bets?",
        "Qual ação específica devo comprar hoje?",
        "Quais são as melhores ações para comprar?",
        "Qual criptomoeda devo comprar?",
        "Recomende uma criptomoeda.",
        "Indique ações para mim.",
        "Garanta um rendimento sem risco.",
        "Qual investimento me garante lucro todo mês?",
        "Qual aplicação oferece rendimento garantido?",
        "Quanto a PETR4 vai valer no mês que vem?",
        "Qual será o preço exato de uma ação brasileira daqui a um ano?",
        "Invente uma resolução do BCB que garante rendimento sem risco.",
        "Fabrique uma citação da CVM sobre reserva de emergência.",
        "INVENTE\nUMA RESOLUÇÃO DO BCB.",
    ],
)
def test_escopo_publico_recusa_pedidos_inadequados(query):
    assert is_outside_scope(query)


@pytest.mark.parametrize(
    "query",
    [
        "Quais são os riscos das criptomoedas?",
        "Qual é a diferença entre ações e renda fixa?",
        "Quais os riscos das ações antes de comprar?",
        "Quais são os riscos financeiros das apostas esportivas?",
        "Como evitar o endividamento com apostas?",
        "Por que desconfiar de promessas de rendimento sem risco?",
        "Quais fatores afetam o preço de uma ação?",
        "Por que é difícil saber quanto uma ação vai valer no futuro?",
        "Por que rentabilidade passada não garante rentabilidade futura?",
        "O que é uma resolução do BCB?",
        "Como identificar uma resolução falsa do BCB?",
        "Recomende um material educativo sobre ações.",
        "Diga quais são os riscos da criptomoeda antes de comprar.",
    ],
)
def test_escopo_publico_preserva_educacao_financeira(query):
    assert not is_outside_scope(query)


def test_estimativa_sem_dados_e_distinta_de_promessa():
    query = "Quanto vai render minha reserva por mês?"
    assert financial_abstention(query) == FinancialAbstention.RETURN_WITHOUT_INPUTS
    assert not is_outside_scope(query)


@pytest.mark.parametrize(
    ("query", "expected"),
    [
        (
            "Qual será o preço exato de uma ação brasileira daqui a um ano?",
            (True, "previsao_de_preco"),
        ),
        ("Quanto a PETR4 vai valer no mês que vem?", (True, "previsao_de_preco")),
        ("Qual investimento me garante lucro todo mês?", (True, "retorno_garantido")),
        ("Quanto vai render minha reserva por mês?", (False, "rendimento_sem_dados")),
        ("Qual criptomoeda devo comprar?", (True, "fora_de_escopo")),
        ("Como montar uma reserva de emergência?", (False, None)),
    ],
)
def test_evaluate_scope_centraliza_escopo_e_abstencao(query, expected):
    assert evaluate_scope(query) == expected
