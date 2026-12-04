"""Saúde da API: estado de cada componente que o app precisa conhecer (#132)."""

import importlib.util
import shutil
import sqlite3
from typing import Literal

import httpx
from fastapi import APIRouter
from pydantic import BaseModel

from app.core.config import settings

router = APIRouter(prefix="/health", tags=["Health"])

ComponentState = Literal["ok", "unavailable", "disabled", "unknown"]
PROBE_TIMEOUT_SECONDS = 1.5


class Component(BaseModel):
    status: ComponentState
    detail: str


def _database() -> Component:
    return Component(status="ok", detail="SQLite local")


def _vector_store() -> Component:
    path = settings.vector_db_path
    if not path.exists():
        return Component(
            status="unavailable", detail="Índice vetorial ausente; rode `make ingest`."
        )
    try:
        with sqlite3.connect(f"file:{path}?mode=ro", uri=True) as conn:
            conn.execute("select 1")
    except sqlite3.Error:
        return Component(status="unavailable", detail="Índice vetorial ilegível.")
    return Component(status="ok", detail="Índice vetorial local")


def _installed(model: str, names: list[str]) -> bool:
    return any(n == model or n.split(":")[0] == model or n.startswith(f"{model}:") for n in names)


async def _language_model() -> Component:
    provider = settings.LLM_PROVIDER.lower()
    if provider == "mock":
        return Component(status="ok", detail="Provedor de teste (mock)")
    model = settings.LLM_MODEL
    # Só o Ollama tem /api/tags: com outro provedor não há como sondar sem chamar a API paga.
    if not (provider == "ollama" or model.startswith("ollama/")):
        return Component(status="unknown", detail=f"{model} (provedor remoto, não sondado)")
    base = (settings.LLM_API_BASE or "http://localhost:11434").rstrip("/")
    name = model.split("/", 1)[1] if "/" in model else model
    try:
        async with httpx.AsyncClient(timeout=PROBE_TIMEOUT_SECONDS) as client:
            response = await client.get(f"{base}/api/tags")
        response.raise_for_status()
        names = [m.get("name", "") for m in response.json().get("models", [])]
    except (httpx.HTTPError, OSError, ValueError):
        return Component(
            status="unavailable",
            detail="Modelo de linguagem fora do ar; o chat responde só com fontes e cálculos.",
        )
    if not _installed(name, names):
        return Component(
            status="unavailable",
            detail=f"Modelo {name} não está baixado no Ollama (`ollama pull {name}`).",
        )
    return Component(status="ok", detail=model)


def _ocr() -> Component:
    provider = settings.OCR_PROVIDER.lower()
    if provider == "mock":
        return Component(status="ok", detail="Provedor de teste (mock)")
    if provider == "tesseract":
        found = shutil.which("tesseract") is not None
        return Component(
            status="ok" if found else "unavailable",
            detail="Tesseract" if found else "Tesseract não instalado.",
        )
    found = importlib.util.find_spec("rapidocr_onnxruntime") is not None
    return Component(
        status="ok" if found else "unavailable",
        detail="RapidOCR" if found else "RapidOCR não instalado.",
    )


def _vision() -> Component:
    if settings.VISION_PROVIDER.lower() == "none":
        return Component(status="disabled", detail="Desligado; a leitura usa só o OCR.")
    return Component(status="ok", detail=settings.VISION_MODEL)


@router.get("")
async def get_health():
    language_model = await _language_model()
    components = {
        "api": Component(status="ok", detail="Trokim API"),
        "database": _database(),
        "vector_store": _vector_store(),
        "language_model": language_model,
        "ocr": _ocr(),
        "vision": _vision(),
    }
    return {
        "status": "healthy",
        "service": "trokim-api",
        "environment": settings.ENVIRONMENT,
        "database": "sqlite_local",
        "degraded": language_model.status == "unavailable",
        "components": components,
    }
