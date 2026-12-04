"""Simulação de cenários sobre o histórico real do usuário (RF08, #130).

Tudo é cálculo determinístico em ``Decimal``: a média dos últimos meses com lançamentos é a
linha de base, e o cenário alternativo aplica cortes por categoria e/ou muda a renda. É uma
**estimativa pela média**: não prevê preço, juros nem rendimento.
"""

from collections import defaultdict
from collections.abc import Sequence
from datetime import date, datetime
from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal
from zoneinfo import ZoneInfo

from pydantic import BaseModel, Field

from app.domain.agents import CalculationResult
from app.domain.models import Transaction
from app.services.calculation_service import CalculationService

SOURCE = "ScenarioService.compare"
CENT = Decimal("0.01")
MIN_MONTHS = 2
MAX_MONTHS = 12


class ScenarioRequest(BaseModel):
    """Cenário alternativo (B) comparado com a média atual (A)."""

    months: int = Field(default=3, ge=MIN_MONTHS, le=MAX_MONTHS, description="Meses de histórico.")
    category_cuts: dict[str, Decimal] = Field(
        default_factory=dict,
        description="Corte percentual (0 a 100) por categoria de despesa, ex.: {'food': 20}.",
    )
    income_change: Decimal = Field(default=Decimal("0"), description="Variação mensal da renda.")
    emergency_goal: Decimal | None = Field(default=None, ge=0, description="Meta de reserva.")
    current_reserve: Decimal = Field(default=Decimal("0"), ge=0, description="Reserva atual.")


class ScenarioResult(BaseModel):
    status: str  # "ok" ou "insufficient_history"
    # Categorias com gasto na janela usada, da maior para a menor (as únicas aceitas num corte).
    categories: list[str] = Field(default_factory=list)
    months_used: list[str] = Field(default_factory=list)
    calculations: list[CalculationResult] = Field(default_factory=list)
    assumptions: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)


def _d(value: float | int | str | Decimal) -> Decimal:
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)


def _calc(key: str, label: str, value: Decimal | int | None, unit: str) -> CalculationResult:
    shown: float | int | str
    if value is None:
        shown = "indisponível"
    elif isinstance(value, Decimal):
        shown = float(value.quantize(CENT, rounding=ROUND_HALF_UP))
    else:
        shown = value
    return CalculationResult(key=key, label=label, value=shown, unit=unit, source=SOURCE)


def _months_to_goal(missing: Decimal, monthly: Decimal) -> int | None:
    if missing <= 0:
        return 0
    if monthly <= 0:
        return None
    return int((missing / monthly).to_integral_value(rounding=ROUND_CEILING))


class ScenarioService:
    @staticmethod
    def compare(
        transactions: Sequence[Transaction],
        request: ScenarioRequest,
        today: date | None = None,
    ) -> ScenarioResult:
        today = today or datetime.now(ZoneInfo("America/Sao_Paulo")).date()
        by_month: dict[tuple[int, int], list[Transaction]] = defaultdict(list)
        for tx in transactions:
            if CalculationService._effect(tx, "competencia") == "count":
                by_month[(tx.date.year, tx.date.month)].append(tx)

        all_keys = sorted(by_month)
        warnings: list[str] = []
        # O mês em curso está incompleto (o salário pode nem ter caído): fica fora da média.
        current = (today.year, today.month)
        if current in all_keys and len(all_keys) - 1 >= MIN_MONTHS:
            all_keys.remove(current)
            warnings.append(
                f"O mês atual ({current[0]:04d}-{current[1]:02d}) está incompleto e ficou "
                "fora da média."
            )
        keys = all_keys[-request.months :]
        if any(
            (b[0] * 12 + b[1]) - (a[0] * 12 + a[1]) != 1
            for a, b in zip(keys, keys[1:], strict=False)
        ):
            warnings.append(
                "Há meses sem lançamentos entre os usados; a média cobre um período mais longo."
            )
        if len(keys) < MIN_MONTHS:
            return ScenarioResult(
                status="insufficient_history",
                months_used=[f"{y:04d}-{m:02d}" for y, m in keys],
                warnings=[
                    "Preciso de pelo menos 2 meses completos com lançamentos para simular um "
                    "cenário; importe mais extratos."
                ],
            )

        income = Decimal("0")
        expenses = Decimal("0")
        by_category: dict[str, Decimal] = defaultdict(Decimal)
        for key in keys:
            summary = CalculationService.calculate_summary(by_month[key])
            income += _d(summary.total_income)
            expenses += _d(summary.total_expenses)
            for category, amount in summary.expenses_by_category.items():
                by_category[category] += _d(amount)
        n = Decimal(len(keys))
        avg_income = income / n
        avg_expenses = expenses / n
        avg_by_category = {c: v / n for c, v in by_category.items()}

        unknown = sorted(set(request.category_cuts) - set(avg_by_category))
        if unknown:
            raise ValueError(
                "Categoria sem gasto no período: "
                + ", ".join(unknown)
                + ". Disponíveis: "
                + ", ".join(sorted(avg_by_category))
            )
        for category, pct in request.category_cuts.items():
            if not Decimal("0") <= pct <= Decimal("100"):
                raise ValueError(f"O corte de '{category}' deve ficar entre 0 e 100.")

        cut_total = sum(
            (avg_by_category[c] * pct / Decimal("100") for c, pct in request.category_cuts.items()),
            Decimal("0"),
        )
        net_a = avg_income - avg_expenses
        income_b = avg_income + request.income_change
        expenses_b = avg_expenses - cut_total
        net_b = income_b - expenses_b
        delta = net_b - net_a

        calcs = [
            _calc("a_income", "Renda mensal média (A)", avg_income, "BRL"),
            _calc("a_expenses", "Despesa mensal média (A)", avg_expenses, "BRL"),
            _calc("a_net", "Sobra mensal média (A)", net_a, "BRL"),
            _calc("b_income", "Renda mensal no cenário B", income_b, "BRL"),
            _calc("b_expenses", "Despesa mensal no cenário B", expenses_b, "BRL"),
            _calc("b_net", "Sobra mensal no cenário B", net_b, "BRL"),
            _calc("delta_monthly", "Diferença mensal (B - A)", delta, "BRL"),
            _calc("delta_6m", "Diferença acumulada em 6 meses", delta * 6, "BRL"),
            _calc("delta_12m", "Diferença acumulada em 12 meses", delta * 12, "BRL"),
            _calc("a_saved_12m", "Sobra acumulada em 12 meses (A)", net_a * 12, "BRL"),
            _calc("b_saved_12m", "Sobra acumulada em 12 meses (B)", net_b * 12, "BRL"),
        ]
        if request.emergency_goal is not None:
            missing = request.emergency_goal - request.current_reserve
            months_a = _months_to_goal(missing, net_a)
            months_b = _months_to_goal(missing, net_b)
            calcs.append(_calc("a_months_to_goal", "Meses para a meta (A)", months_a, "meses"))
            calcs.append(_calc("b_months_to_goal", "Meses para a meta (B)", months_b, "meses"))
            if months_a is None:
                warnings.append(
                    "Sem sobra mensal positiva, a meta não é atingida na média atual (A)."
                )
            if months_b is None:
                warnings.append("Sem sobra mensal positiva, a meta não é atingida no cenário B.")
        if net_a <= 0:
            warnings.append("Na média atual não sobra dinheiro no mês; o cenário A não poupa.")

        return ScenarioResult(
            status="ok",
            categories=[c for c, _ in sorted(avg_by_category.items(), key=lambda kv: -kv[1])],
            months_used=[f"{y:04d}-{m:02d}" for y, m in keys],
            calculations=calcs,
            assumptions=[
                f"Estimativa pela média dos meses {keys[0][0]:04d}-{keys[0][1]:02d} a "
                f"{keys[-1][0]:04d}-{keys[-1][1]:02d}; não prevê preço, juros nem rendimento.",
                "Transferências entre contas próprias e pagamento de fatura ficam fora.",
            ],
            warnings=warnings,
        )
