from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import app

client = TestClient(app)


def test_demo_fica_isolada_da_biblioteca_do_usuario(monkeypatch):
    monkeypatch.setattr(settings, "LLM_PROVIDER", "mock")
    personal = {
        "transactions": [
            {
                "account_id": "teste:pessoal",
                "description": "Lançamento fictício do usuário",
                "amount": 42,
                "date": "2026-11-07",
                "type": "debit",
            }
        ],
        "category_rules": {"mercado": "alimentacao"},
    }
    assert client.put("/v1/library/snapshot", json=personal).status_code == 200
    before = client.get("/v1/library/snapshot").json()

    response = client.get("/v1/demo")
    assert response.status_code == 200
    data = response.json()
    assert len(data["accounts"]) == 2
    assert {row["date"][:7] for row in data["transactions"]} == {
        "2026-09",
        "2026-10",
        "2026-11",
    }
    assert {row["account_id"] for row in data["transactions"]} == {"demo:conta", "demo:cartao"}
    assert data["installments"]["total_remaining"] == 95
    assert [row["amount"] for row in data["transfers"]] == [220]
    assert data["summary"]["excluded_count"] == 2

    receipt = client.get("/v1/demo/receipt")
    assert receipt.headers["content-type"] == "image/png"
    assert receipt.content.startswith(b"\x89PNG")
    document = next(row for row in data["transactions"] if row["origin"] == "documento")
    question = {"message": f"Quanto gastei na {document['description']}?"}
    answer = client.post("/v1/demo/agents/ask", json=question)
    assert answer.status_code == 200
    assert answer.json()["calculations"][0]["value"] == document["amount"]

    assert client.delete("/v1/demo/transactions/clear").status_code == 404
    assert client.put("/v1/demo/library/snapshot", json={}).status_code == 404
    assert client.get("/v1/library/snapshot").json() == before
    assert client.get("/v1/demo").json() == data
