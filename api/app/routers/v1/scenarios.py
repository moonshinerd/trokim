from fastapi import APIRouter, HTTPException

from app.services.library_service import LIBRARY
from app.services.scenario_service import ScenarioRequest, ScenarioResult, ScenarioService

router = APIRouter(prefix="/scenarios", tags=["Budgets & Scenarios"])


@router.post(
    "/compare",
    response_model=ScenarioResult,
    summary="Compara a média atual (A) com um cenário alternativo (B)",
    description=(
        "Usa o histórico importado: média dos últimos meses com lançamentos, cortes por "
        "categoria, variação de renda e meta de reserva. Estimativa pela média, sem prever "
        "preço nem rendimento."
    ),
)
async def compare_scenarios(request: ScenarioRequest) -> ScenarioResult:
    try:
        return ScenarioService.compare(LIBRARY.transactions, request)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
