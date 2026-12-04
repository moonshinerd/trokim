import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_health_endpoint():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/v1/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "trokim-api"


@pytest.mark.asyncio
async def test_root_endpoint():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["project"] == "Trokim"


@pytest.mark.asyncio
async def test_health_detalha_os_seis_componentes(monkeypatch):
    from app.core.config import settings

    monkeypatch.setattr(settings, "LLM_PROVIDER", "mock")
    monkeypatch.setattr(settings, "OCR_PROVIDER", "mock")
    monkeypatch.setattr(settings, "VISION_PROVIDER", "none")
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        data = (await client.get("/v1/health")).json()
    assert set(data["components"]) == {
        "api",
        "database",
        "vector_store",
        "language_model",
        "ocr",
        "vision",
    }
    assert data["components"]["language_model"]["status"] == "ok"
    assert data["components"]["vision"]["status"] == "disabled"
    assert data["degraded"] is False


@pytest.mark.asyncio
async def test_health_marca_modelo_fora_do_ar_como_degradado(monkeypatch):
    from app.core.config import settings

    monkeypatch.setattr(settings, "LLM_PROVIDER", "litellm")
    monkeypatch.setattr(settings, "LLM_API_BASE", "http://127.0.0.1:9")
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        data = (await client.get("/v1/health")).json()
    assert data["components"]["language_model"]["status"] == "unavailable"
    assert data["degraded"] is True
    assert data["status"] == "healthy"
