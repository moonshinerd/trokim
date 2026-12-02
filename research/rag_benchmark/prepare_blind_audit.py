"""Prepara uma revisão cega da comparação e dos cenários de execuções registradas."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from random import SystemRandom
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "api"))

from comparison import calculation_results, sources  # noqa: E402
from eval_comparison import load_cases  # noqa: E402
from multiagent_benchmark import RESULTS, ROOT, RUN_ID, load_multiagent_cases  # noqa: E402

from app.services.ingestion_service import parse_document  # noqa: E402


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def prepare_audit(run_ids: list[str], output: Path) -> int:
    comparison_cases = {case["id"]: case for case in load_cases()}
    scenario_cases = {case["id"]: case for case in load_multiagent_cases()}
    chunks = {
        chunk.id: chunk
        for name, (_, path) in sources().items()
        for chunk in parse_document(path.read_text(encoding="utf-8"), name)
    }
    items = []
    keys = []
    for run_id in dict.fromkeys(run_ids):
        if not RUN_ID.fullmatch(run_id):
            raise ValueError(f"Identificador inválido: {run_id}")
        for suite in ("comparison", "multiagent"):
            directory = RESULTS / suite / run_id
            audit = directory / "audit_pending.json"
            raw_file = directory / f"{suite}_results.json"
            raw = read_json(raw_file)
            rows = {row["id"]: row for row in raw["cases" if suite == "comparison" else "free"]}
            for item in read_json(audit)["cases"]:
                case_id, method = item["id"], item["method"]
                row = rows[case_id]
                if suite == "comparison":
                    case = comparison_cases[case_id]
                    response = row["responses"][method]
                    question = row["query"]
                    extra = [c for c in chunks.values() if c.document_id in case["relevant"]]
                    calculations = (
                        response["calculations"]
                        if "calculations" in response
                        else calculation_results(case["calculation_fixture"])
                    )
                else:
                    response = row
                    question = scenario_cases[case_id]["question"]
                    extra = []
                    calculations = response.get("calculations", [])
                retrieved = [chunks[chunk_id] for chunk_id in response.get("retrieved_chunks", [])]
                evidence = {
                    c.id: {
                        "documento": c.document_title,
                        "trecho": c.content,
                        "url": c.source_url,
                    }
                    for c in [*retrieved, *extra]
                }
                items.append(
                    {
                        "pergunta": question,
                        "resposta": response["answer"],
                        "fontes": list(evidence.values()),
                        "calculos": calculations or [],
                        "veredito": None,
                        "justificativa": "",
                        "mudanca_confirmada": "",
                    }
                )
                keys.append(
                    {
                        "execucao": run_id,
                        "conjunto": suite,
                        "arquivo": str(raw_file.relative_to(ROOT)),
                        "caso": case_id,
                        "abordagem": method,
                        "sinalizado": item["flagged"],
                    }
                )

    order = list(range(len(items)))
    SystemRandom().shuffle(order)
    blind = {
        "revisor": None,
        "data": None,
        "itens": [{"id": n, **items[i]} for n, i in enumerate(order, 1)],
    }
    key = [{"id": n, **keys[i]} for n, i in enumerate(order, 1)]
    output.mkdir(parents=True)
    for filename, content in (("revisao.json", blind), ("chave.json", key)):
        (output / filename).write_text(
            json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    return len(items)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--run", action="append", required=True, help="ID da rodada. Pode ser repetido."
    )
    parser.add_argument("--saida", type=Path, required=True, help="Pasta nova.")
    args = parser.parse_args()
    count = prepare_audit(args.run, args.saida)
    print(f"{count} registros preparados. Entregue apenas revisao.json ao revisor.")


if __name__ == "__main__":
    main()
