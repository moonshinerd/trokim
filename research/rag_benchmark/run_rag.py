"""Registra uma execução do benchmark de recuperação em uma pasta nova."""

import argparse
import json
from datetime import UTC, datetime

from eval_rag import evaluate
from multiagent_benchmark import RESULTS, check_new_run, git_commit


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args(argv)
    output = RESULTS / "rag" / args.run_id
    try:
        check_new_run(args.run_id, output)
        commit, dirty = git_commit()
        started_at = datetime.now(UTC).isoformat()
        report = evaluate()
        record = {
            "run_id": args.run_id,
            "generated_at": started_at,
            "reference_commit": commit,
            "working_tree_dirty": dirty,
            **report,
        }
        output.mkdir(parents=True, exist_ok=True)
        with (output / "run.json").open("x", encoding="utf-8") as stream:
            json.dump(record, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
    except (ValueError, OSError) as error:
        parser.error(str(error))

    print(f"Execução RAG registrada em {output}")
    print(json.dumps(report["metrics"], ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
