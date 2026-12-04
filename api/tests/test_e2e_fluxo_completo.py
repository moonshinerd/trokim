"""Fluxo ponta a ponta da API (#126), sem internet, sem Ollama e sem chave de API.

Importa um extrato sintético, consulta o resumo, pergunta ao multiagente (com o modelo ligado e
fora do ar), simula um cenário, faz backup e restaura. Também cobre os casos de borda do
envio de arquivos.
"""

import pytest
from fastapi.testclient import TestClient
from test_agents_api import FailingMockLLM, GroundedMockLLM
from test_document_agent import picture
from test_documents_api import CONFIRM, extract, ocr_for, pipeline_with
from test_transactions_api import OFX_SINTETICO

from app.main import app
from app.routers.v1.agents import get_orchestrator
from app.routers.v1.documents import get_document_pipeline
from app.services.agents.analysis import AnalysisAgent
from app.services.agents.communication import CommunicationAgent
from app.services.agents.orchestrator import Orchestrator
from app.services.agents.research import ResearchAgent
from app.services.agents.validation import ValidationAgent
from app.services.library_service import LIBRARY

PERGUNTA = "Quanto gastei em novembro de 2026?"
SENHA = "senha-de-teste-123"


class SemBaseRag:
    """Pergunta sobre os dados do usuário não consulta o RAG; falha alto se consultar."""

    async def search(self, *args, **kwargs):
        raise AssertionError("A consulta aos dados do usuário não deve usar o RAG.")


def orquestrador(llm):
    return lambda: Orchestrator(
        research=ResearchAgent(rag_service=SemBaseRag()),
        analysis=AnalysisAgent(),
        communication=CommunicationAgent(llm_provider=llm),
        validation=ValidationAgent(),
    )


@pytest.fixture
def client():
    previous = app.dependency_overrides.copy()
    LIBRARY.reset()
    app.dependency_overrides[get_orchestrator] = orquestrador(GroundedMockLLM(model_name="mock"))
    app.dependency_overrides[get_document_pipeline] = pipeline_with(ocr_for())
    with TestClient(app) as c:
        yield c
    LIBRARY.reset()
    app.dependency_overrides.clear()
    app.dependency_overrides.update(previous)


def enviar(client, conteudo=OFX_SINTETICO, nome="extrato.ofx"):
    return client.post("/v1/transactions/upload", files={"file": (nome, conteudo)})


def test_fluxo_completo_importar_consultar_simular_e_restaurar(client):
    # 1. importar
    assert enviar(client).json()["imported_count"] == 2

    # 2. resumo determinístico
    resumo = client.get("/v1/transactions/summary").json()
    assert (resumo["total_income"], resumo["total_expenses"]) == (5000.0, 342.8)

    # 3. chat multiagente sobre os dados, com a trilha dos agentes
    resp = client.post("/v1/agents/ask", json={"message": PERGUNTA})
    assert resp.status_code == 200
    chat = resp.json()
    assert chat["status"] == "answered" and chat["degraded"] is False
    assert "342.8 BRL" in chat["answer"]
    assert chat["calculations"]
    assert {c["source"] for c in chat["calculations"]} == {"FinancialQueryService"}
    assert [s["agent"] for s in chat["steps"]][:1] == ["research"]

    # 4. um único mês não basta para simular: aviso, nunca um número enganoso
    cenario = client.post("/v1/scenarios/compare", json={}).json()
    assert cenario["status"] == "insufficient_history" and cenario["calculations"] == []

    # 5. backup criptografado e restauração em biblioteca vazia
    backup = client.post("/v1/backup/export", json={"passphrase": SENHA})
    assert backup.status_code == 200 and OFX_SINTETICO[:20] not in backup.content
    LIBRARY.reset()
    restaurado = client.post(
        "/v1/backup/import",
        files={"file": ("b.trokim", backup.content)},
        data={"passphrase": SENHA, "mode": "substituir"},
    )
    assert restaurado.status_code == 200
    assert client.get("/v1/transactions/summary").json()["total_expenses"] == 342.8


def test_fluxo_documento_extrair_revisar_e_confirmar(client):
    extraido = extract(client).json()
    assert extraido["can_confirm"] is True and LIBRARY.transactions == []
    confirmado = client.post("/v1/documents/confirm", json=CONFIRM)
    assert confirmado.status_code == 200
    assert len(LIBRARY.transactions) == 1
    assert client.get("/v1/transactions/summary").json()["total_expenses"] == 12.5


def test_modelo_fora_do_ar_ainda_responde_sobre_os_dados(client):
    enviar(client)
    app.dependency_overrides[get_orchestrator] = orquestrador(FailingMockLLM())
    resp = client.post("/v1/agents/ask", json={"message": PERGUNTA})
    assert resp.status_code == 200
    data = resp.json()
    assert data["degraded"] is True and data["status"] == "answered"
    assert data["answer"].startswith("Modo sem modelo de linguagem")
    assert "342.8 BRL" in data["answer"]


def test_reimportar_o_mesmo_extrato_nao_duplica(client):
    enviar(client)
    segunda = enviar(client).json()
    assert segunda["duplicate_count"] == 2
    assert client.get("/v1/transactions/summary").json()["total_expenses"] == 342.8


@pytest.mark.parametrize(
    "conteudo,nome",
    [(b"", "vazio.ofx"), (b"isto nao e um extrato", "lixo.ofx"), (b"%PDF-1.4 quebrado", "x.pdf")],
)
def test_arquivo_vazio_ou_corrompido_vira_erro_do_cliente(client, conteudo, nome):
    resp = enviar(client, conteudo, nome)
    assert 400 <= resp.status_code < 500
    assert LIBRARY.transactions == []


def test_resumo_sem_lancamentos_e_zerado(client):
    resumo = client.get("/v1/transactions/summary").json()
    assert (resumo["total_income"], resumo["total_expenses"], resumo["transaction_count"]) == (
        0.0,
        0.0,
        0,
    )


def test_backup_com_senha_errada_e_recusado_sem_alterar_a_biblioteca(client):
    enviar(client)
    backup = client.post("/v1/backup/export", json={"passphrase": SENHA}).content
    resp = client.post(
        "/v1/backup/import",
        files={"file": ("b.trokim", backup)},
        data={"passphrase": "outra-senha-errada", "mode": "substituir"},
    )
    assert resp.status_code == 400
    assert len(LIBRARY.transactions) == 2


def test_documento_sem_tipo_suportado_e_415(client):
    resp = client.post("/v1/documents/extract", files={"file": ("a.txt", b"texto puro")})
    assert resp.status_code == 415


def test_health_e_raiz_respondem_sem_dependencias_externas(client):
    assert client.get("/v1/health").status_code == 200
    assert client.get("/").json()["project"] == "Trokim"


def test_picture_fixture_importavel():
    assert picture()  # garante que o gerador sintético de imagem segue disponível


def test_envio_acima_do_teto_e_recusado_com_413(client, monkeypatch):
    from app.routers.v1 import transactions

    monkeypatch.setattr(transactions, "MAX_UPLOAD_BYTES", 100)
    resp = enviar(client, b"x" * 101)
    assert resp.status_code == 413
    assert "20 MiB" in resp.json()["detail"]
    assert LIBRARY.transactions == []


def test_erro_de_leitura_nao_vaza_detalhe_interno(client):
    resp = enviar(client, b"isto nao e um extrato", "lixo.ofx")
    assert resp.status_code == 400
    assert (
        "Traceback" not in resp.text and "Confira se é um extrato válido" in resp.json()["detail"]
    )
