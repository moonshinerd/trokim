"""Simulação de cenários (RF08, #130): valores esperados conferidos à mão, em ``Decimal``.

Extrato sintético de três meses, uma conta. Transferência própria e pagamento de fatura ficam
fora dos totais; o estorno abate a despesa.

| Mês | Renda | Moradia | Alimentação | Despesa |
|-----|-------|---------|-------------|---------|
| out | 5.000 | 1.200   | 800         | 2.000   |
| nov | 5.000 | 1.200   | 600 - 50    | 1.750   |
| dez | 5.200 | 1.200   | 700         | 1.900   |

Médias: renda 15.200/3 = 5.066,67; despesa 5.650/3 = 1.883,33; sobra 3.183,33. Alimentação
média 2.050/3 = 683,33; corte de 20% = 136,67 por mês (820,00 em 6 meses, 1.640,00 em 12).
"""

from datetime import date
from decimal import Decimal

import pytest
from fastapi.testclient import TestClient

from app.domain.models import (
    Transaction,
    TransactionCategory,
    TransactionNature,
    TransactionType,
)
from app.main import app
from app.services.library_service import LIBRARY
from app.services.scenario_service import ScenarioRequest, ScenarioResult, ScenarioService

HOJE = date(2027, 1, 15)  # depois de dezembro: nenhum mês do extrato está em curso
C = TransactionCategory
N = TransactionNature
DEBIT, CREDIT = TransactionType.DEBIT, TransactionType.CREDIT


def tx(day, amount, kind=DEBIT, nature=N.OTHER, category=C.OTHER, merchant="Lugar"):
    return Transaction(
        id=f"{day}-{amount}-{kind}-{category}-{nature}",
        account_id="nubank:cc",
        description=merchant,
        amount=amount,
        date=date.fromisoformat(day),
        type=kind,
        nature=nature,
        merchant=merchant,
        category=category,
    )


@pytest.fixture
def extrato() -> list[Transaction]:
    return [
        tx("2026-10-05", 5000, CREDIT, category=C.INCOME, merchant="Salário"),
        tx("2026-10-10", 1200, category=C.HOUSING),
        tx("2026-10-12", 800, category=C.FOOD),
        tx("2026-10-20", 300, nature=N.INTERNAL_TRANSFER),
        tx("2026-10-25", 700, nature=N.CARD_PAYMENT),
        tx("2026-11-05", 5000, CREDIT, category=C.INCOME, merchant="Salário"),
        tx("2026-11-10", 1200, category=C.HOUSING),
        tx("2026-11-12", 600, category=C.FOOD),
        tx("2026-11-15", 50, CREDIT, nature=N.REFUND, category=C.FOOD),
        tx("2026-12-05", 5200, CREDIT, category=C.INCOME, merchant="Salário"),
        tx("2026-12-10", 1200, category=C.HOUSING),
        tx("2026-12-12", 700, category=C.FOOD),
    ]


def val(result: ScenarioResult, key: str) -> Decimal:
    item = next(c for c in result.calculations if c.key == key)
    return Decimal(str(item.value))


def test_linha_de_base_exclui_transferencia_e_pagamento_de_fatura(extrato):
    r = ScenarioService.compare(extrato, ScenarioRequest(), HOJE)
    assert r.status == "ok"
    assert r.months_used == ["2026-10", "2026-11", "2026-12"]
    assert val(r, "a_income") == Decimal("5066.67")
    assert val(r, "a_expenses") == Decimal("1883.33")
    assert val(r, "a_net") == Decimal("3183.33")


def test_corte_de_20_por_cento_em_alimentacao(extrato):
    r = ScenarioService.compare(extrato, ScenarioRequest(category_cuts={"alimentacao": 20}), HOJE)
    assert val(r, "b_expenses") == Decimal("1746.67")
    assert val(r, "b_net") == Decimal("3320.00")
    assert val(r, "delta_monthly") == Decimal("136.67")
    assert val(r, "delta_6m") == Decimal("820.00")
    assert val(r, "delta_12m") == Decimal("1640.00")
    assert val(r, "b_saved_12m") == Decimal("39840.00")


def test_mudanca_de_renda_sem_corte(extrato):
    r = ScenarioService.compare(extrato, ScenarioRequest(income_change=Decimal("-500")), HOJE)
    assert val(r, "b_net") == Decimal("2683.33")
    assert val(r, "delta_monthly") == Decimal("-500.00")


def test_meses_para_a_meta_de_reserva(extrato):
    r = ScenarioService.compare(
        extrato,
        ScenarioRequest(
            category_cuts={"alimentacao": 20},
            emergency_goal=Decimal("33200"),
            current_reserve=Decimal("0"),
        ),
        HOJE,
    )
    assert val(r, "a_months_to_goal") == 11  # 33.200 / 3.183,33 = 10,43
    assert val(r, "b_months_to_goal") == 10  # 33.200 / 3.320,00 = 10,00


def test_meta_ja_atingida_leva_zero_meses(extrato):
    r = ScenarioService.compare(
        extrato,
        ScenarioRequest(emergency_goal=Decimal("1000"), current_reserve=Decimal("1500")),
        HOJE,
    )
    assert val(r, "a_months_to_goal") == 0


def test_sem_sobra_a_meta_nao_e_atingida(extrato):
    r = ScenarioService.compare(
        extrato,
        ScenarioRequest(income_change=Decimal("-6000"), emergency_goal=Decimal("1000")),
        HOJE,
    )
    assert any(c.value == "indisponível" for c in r.calculations)
    assert any("meta não é atingida" in w for w in r.warnings)


def test_pouco_historico_devolve_aviso_e_nenhum_numero():
    r = ScenarioService.compare(
        [tx("2026-10-05", 5000, CREDIT, category=C.INCOME), tx("2026-10-10", 1200)],
        ScenarioRequest(),
        HOJE,
    )
    assert r.status == "insufficient_history"
    assert r.calculations == []
    assert "2 meses completos" in r.warnings[0]


def test_periodo_sem_lancamento_tambem_pede_mais_historico():
    assert ScenarioService.compare([], ScenarioRequest(), HOJE).status == "insufficient_history"


def test_categoria_sem_gasto_e_erro_explicado(extrato):
    with pytest.raises(ValueError, match="Categoria sem gasto"):
        ScenarioService.compare(extrato, ScenarioRequest(category_cuts={"lazer": 10}), HOJE)


def test_corte_fora_de_0_a_100_e_erro(extrato):
    with pytest.raises(ValueError, match="entre 0 e 100"):
        ScenarioService.compare(extrato, ScenarioRequest(category_cuts={"alimentacao": 120}), HOJE)


def test_janela_usa_so_os_ultimos_meses(extrato):
    r = ScenarioService.compare(extrato, ScenarioRequest(months=2), HOJE)
    assert r.months_used == ["2026-11", "2026-12"]
    assert val(r, "a_income") == Decimal("5100.00")  # (5.000 + 5.200) / 2
    assert val(r, "a_expenses") == Decimal("1825.00")  # (1.750 + 1.900) / 2


def test_endpoint_usa_a_biblioteca(extrato):
    LIBRARY.transactions.extend(extrato)
    client = TestClient(app)
    resp = client.post("/v1/scenarios/compare", json={"category_cuts": {"alimentacao": "20"}})
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "ok"
    assert {c["source"] for c in body["calculations"]} == {"ScenarioService.compare"}
    assert any("não prevê preço" in a for a in body["assumptions"])


def test_endpoint_categoria_invalida_responde_422(extrato):
    LIBRARY.transactions.extend(extrato)
    resp = TestClient(app).post("/v1/scenarios/compare", json={"category_cuts": {"lazer": "10"}})
    assert resp.status_code == 422
    assert "Disponíveis" in resp.json()["detail"]


def test_endpoint_rejeita_janela_invalida():
    assert TestClient(app).post("/v1/scenarios/compare", json={"months": 1}).status_code == 422


def test_mes_em_curso_fica_fora_da_media(extrato):
    r = ScenarioService.compare(extrato, ScenarioRequest(), date(2026, 12, 4))
    assert r.months_used == ["2026-10", "2026-11"]
    assert any("incompleto" in w for w in r.warnings)
    assert val(r, "a_income") == Decimal("5000.00")  # dezembro (5.200) não entra


def test_lista_as_categorias_aceitas_da_maior_para_a_menor(extrato):
    r = ScenarioService.compare(extrato, ScenarioRequest(), HOJE)
    assert r.categories == ["moradia", "alimentacao"]


def test_meses_nao_consecutivos_geram_aviso(extrato):
    sem_novembro = [t for t in extrato if t.date.month != 11]
    r = ScenarioService.compare(sem_novembro, ScenarioRequest(), HOJE)
    assert r.months_used == ["2026-10", "2026-12"]
    assert any("sem lançamentos" in w for w in r.warnings)


def test_aviso_da_meta_separa_a_media_atual_do_cenario_b(extrato):
    r = ScenarioService.compare(
        extrato,
        ScenarioRequest(income_change=Decimal("-3200"), emergency_goal=Decimal("1000")),
        HOJE,
    )
    # A sobra 3.183,33; B (renda -3.200) fica negativa: só o aviso do cenário B aparece
    assert any("no cenário B" in w for w in r.warnings)
    assert not any("média atual (A)" in w for w in r.warnings)
