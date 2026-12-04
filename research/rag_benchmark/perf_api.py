"""Medição de desempenho da API (#126): p50 e p95 por endpoint e partida a frio.

Roda a API em processo (``TestClient``), sem internet, sem Ollama e com banco temporário, com o
extrato sintético de três meses. O modelo de linguagem e o OCR são ``mock``: mede a **API**, não
o modelo. Os números dependem da máquina; o arquivo registra o ambiente.

Uso, pela raiz: ``api/.venv/bin/python research/rag_benchmark/perf_api.py [--runs 50]``.
Saída: ``research/rag_benchmark/results/performance/api_perf.json`` e uma tabela no terminal.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import sys
import tempfile
import time
from datetime import UTC, datetime
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "research" / "rag_benchmark" / "results" / "performance" / "api_perf.json"

_TMP = tempfile.mkdtemp(prefix="trokim-perf-")
os.environ.update(
    {
        "DATABASE_URL": f"sqlite+aiosqlite:///{_TMP}/perf.db",
        "RAG_VECTOR_DB_PATH": f"{_TMP}/vector.db",
        "LIBRARY_PERSISTENCE": "false",
        "LLM_PROVIDER": "mock",
        "OCR_PROVIDER": "mock",
        "VISION_PROVIDER": "none",
    }
)
sys.path.insert(0, str(ROOT / "api"))


def _ofx(month: int, salary: str, market: str) -> bytes:
    return f"""OFXHEADER:100
DATA:OFXSGML
VERSION:102
SECURITY:NONE
ENCODING:USASCII
CHARSET:1252
COMPRESSION:NONE
OLDFILEUID:NONE
NEWFILEUID:NONE

<OFX>
<SIGNONMSGSRSV1><SONRS><STATUS><CODE>0<SEVERITY>INFO</STATUS>
<DTSERVER>2026{month:02d}01<LANGUAGE>POR</SONRS></SIGNONMSGSRSV1>
<BANKMSGSRSV1><STMTTRNRS><TRNUID>1<STATUS><CODE>0<SEVERITY>INFO</STATUS>
<STMTRS><CURDEF>BRL
<BANKACCTFROM><BANKID>000<ACCTID>12345<ACCTTYPE>CHECKING</BANKACCTFROM>
<BANKTRANLIST><DTSTART>2026{month:02d}01<DTEND>2026{month:02d}28
<STMTTRN><TRNTYPE>CREDIT<DTPOSTED>2026{month:02d}01<TRNAMT>{salary}<FITID>{month}1
<MEMO>SALARIO SINTETICO</STMTTRN>
<STMTTRN><TRNTYPE>DEBIT<DTPOSTED>2026{month:02d}03<TRNAMT>-{market}<FITID>{month}2
<MEMO>SUPERMERCADO SINTETICO</STMTTRN>
</BANKTRANLIST>
</STMTRS></STMTTRNRS></BANKMSGSRSV1>
</OFX>
""".encode("ascii")


def percentile(values: list[float], pct: float) -> float:
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, round(pct / 100 * (len(ordered) - 1))))
    return ordered[index]


def summarize(samples_ms: list[float]) -> dict[str, float]:
    return {
        "runs": len(samples_ms),
        "p50_ms": round(median(samples_ms), 2),
        "p95_ms": round(percentile(samples_ms, 95), 2),
        "max_ms": round(max(samples_ms), 2),
    }


def measure(call, runs: int) -> dict[str, float]:
    samples = []
    for _ in range(runs):
        started = time.perf_counter()
        response = call()
        samples.append((time.perf_counter() - started) * 1000)
        if response.status_code >= 500:
            raise RuntimeError(f"Falha {response.status_code}: {response.text[:200]}")
    return summarize(samples)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=int, default=50)
    args = parser.parse_args()

    started = time.perf_counter()
    from fastapi.testclient import TestClient

    from app.main import app
    from app.services.library_service import LIBRARY

    with TestClient(app) as client:
        cold_start_ms = (time.perf_counter() - started) * 1000
        LIBRARY.reset()
        for month, salary, market in (
            (9, "5000.00", "800.00"),
            (10, "5000.00", "700.00"),
        ):
            client.post(
                "/v1/transactions/upload",
                files={"file": (f"m{month}.ofx", _ofx(month, salary, market))},
            )
        client.post(
            "/v1/transactions/upload",
            files={"file": ("m11.ofx", _ofx(11, "5200.00", "650.00"))},
        )
        check = client.post("/v1/scenarios/compare", json={}).json()
        if check["status"] != "ok":  # a medição só vale com o extrato carregado
            raise RuntimeError(f"Extrato sintético não carregou: {check}")
        results = {
            "GET /v1/health": measure(lambda: client.get("/v1/health"), args.runs),
            "GET /v1/transactions/summary": measure(
                lambda: client.get("/v1/transactions/summary"), args.runs
            ),
            "POST /v1/scenarios/compare": measure(
                lambda: client.post(
                    "/v1/scenarios/compare", json={"category_cuts": {"alimentacao": 20}}
                ),
                args.runs,
            ),
            "POST /v1/agents/ask (consulta aos dados)": measure(
                lambda: client.post(
                    "/v1/agents/ask",
                    json={"message": "Quanto gastei em novembro de 2026?"},
                ),
                args.runs,
            ),
        }

    report = {
        "generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "environment": {
            "python": platform.python_version(),
            "machine": platform.machine(),
            "system": platform.platform(),
        },
        "note": "API em processo, LLM e OCR mock, banco temporário; mede a API, não o modelo.",
        "cold_start_ms": round(cold_start_ms, 1),
        "endpoints": results,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Partida a frio: {report['cold_start_ms']} ms")
    for name, stats in results.items():
        print(f"{name:45s} p50={stats['p50_ms']:8.2f} ms  p95={stats['p95_ms']:8.2f} ms")


if __name__ == "__main__":
    main()
