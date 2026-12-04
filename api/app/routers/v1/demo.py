"""Consultas isoladas sobre dados fictícios (RF35)."""

from functools import cache
from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import FileResponse
from pydantic import BaseModel

from app.domain.agents import MultiAgentResponse
from app.domain.models import FinancialSummary, Transaction
from app.domain.snapshot import LibrarySnapshot
from app.routers.v1.agents import AgentAskRequest, ask_multiagent_system, get_orchestrator
from app.services.agents.orchestrator import Orchestrator
from app.services.calculation_service import CalculationService
from app.services.import_service import account_label
from app.services.installment_service import InstallmentService
from app.services.library_service import Library
from app.services.library_store import apply_snapshot
from app.services.transfer_service import TransferService

router = APIRouter(prefix="/demo", tags=["Demonstração"])
_DATA = Path(__file__).resolve().parents[4] / "research" / "synthetic_data"


@cache
def _snapshot() -> LibrarySnapshot:
    return LibrarySnapshot.model_validate_json((_DATA / "demo_snapshot.json").read_bytes())


def get_demo_library() -> Library:
    library = Library()
    try:
        apply_snapshot(library, _snapshot().model_copy(deep=True))
    except (ValueError, OSError) as exc:
        raise HTTPException(503, "Os dados de demonstração estão indisponíveis.") from exc
    return library


class DemoOverview(BaseModel):
    summary: FinancialSummary
    accounts: list[str]
    transactions: list[Transaction]
    installments: dict[str, object]
    transfers: list[dict[str, object]]


@router.get("", response_model=DemoOverview)
def overview(library: Annotated[Library, Depends(get_demo_library)]) -> DemoOverview:
    transfers = TransferService.confirmed_list(library)
    for item in transfers:
        item["from_label"] = account_label(library.accounts[str(item["from_account"])])
        item["to_label"] = account_label(library.accounts[str(item["to_account"])])
    return DemoOverview(
        summary=CalculationService.calculate_summary(library.transactions),
        accounts=[account_label(account) for account in library.accounts.values()],
        transactions=sorted(library.transactions, key=lambda tx: tx.date, reverse=True),
        installments=InstallmentService.build(library.transactions),
        transfers=transfers,
    )


@router.get("/receipt", response_class=FileResponse)
def example_receipt() -> FileResponse:
    receipt = _DATA / "document_images" / "D01.png"
    if not receipt.is_file():
        raise HTTPException(503, "O comprovante de demonstração está indisponível.")
    return FileResponse(receipt, media_type="image/png")


@router.post("/agents/ask", response_model=MultiAgentResponse)
async def ask_demo(
    request: AgentAskRequest,
    connection: Request,
    orchestrator: Annotated[Orchestrator, Depends(get_orchestrator)],
    library: Annotated[Library, Depends(get_demo_library)],
) -> MultiAgentResponse:
    return await ask_multiagent_system(request, connection, orchestrator, library)
