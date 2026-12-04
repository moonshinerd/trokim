"""Gera os gráficos versionados do benchmark (Semana 2) e da comparação LLM x RAG (Semana 3).

Uso (matplotlib não é dependência do projeto; o `uv` o traz só para este comando):

    make report-charts

Cada execução da comparação mora em `results/comparison/<run_id>/` com um `run.json`
(data, commit, modelo, parâmetros e métricas). Os gráficos de cada execução vão para
`docs/assets/comparacao/<run_id>/`, os da Semana 2 para `docs/assets/comparacao/semana2/`
e a comparação entre execuções para `docs/assets/comparacao/entre-execucoes/`. Para
registrar uma nova execução, veja `docs/pesquisa/resultados.md`.

Cores: quatro primeiras posições da paleta categórica validada (azul, laranja, verde-água e
amarelo, este para o multiagente da Semana 4), sempre com o valor escrito em cada barra,
porque verde-água e amarelo têm contraste baixo sobre o branco. Os cenários multiagente
(`results/multiagent/<run_id>/`) ganham dois gráficos na pasta da execução de mesmo id.
Os cenários do chat com dados do usuário (`results/chat_dados/<run_id>/`) vão para
`docs/assets/chat_dados/<run_id>/`, pasta separada para não colidir com o legado.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "research/rag_benchmark/results"
OUT_DIR = ROOT / "docs/assets/comparacao"

SURFACE = "#ffffff"
INK = "#0b0b0b"
INK_2 = "#52514e"
GRID = "#e4e3df"
BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"

KEYS = ["llm_pura", "rag_ingenuo", "trokim_estruturado"]
LABELS = ["LLM pura", "RAG ingênuo", "Trokim estruturado"]
COLORS = [BLUE, ORANGE, AQUA]
# A cor segue a abordagem, nunca a posição (o multiagente é sempre amarelo).
ALL_KEYS = [*KEYS, "multiagente"]
LABEL_OF = dict(zip(ALL_KEYS, [*LABELS, "Multiagente"], strict=True))
COLOR_OF = dict(zip(ALL_KEYS, [*COLORS, YELLOW], strict=True))
REFERENCE_MODEL = "ollama/qwen2.5:1.5b"  # variação entre execuções: só o mesmo modelo


def run_keys(run: dict) -> list[str]:
    return [k for k in ALL_KEYS if k in run["approaches"]]


# Metas da Entrega 2 (docs/rag/index.md).
WEEK2_TARGETS = {"recall_at_3": 0.90, "grounded_accuracy": 0.90, "abstention_accuracy": 1.00}
WEEK2_NAMES = {
    "recall_at_3": "Recall@3",
    "grounded_accuracy": "Resposta fundamentada",
    "abstention_accuracy": "Abstenção correta",
}


def pct(value: float, digits: int = 1) -> str:
    return f"{value:.{digits}f}".replace(".", ",") + "%"


def style(ax, *, grid_axis: str = "y") -> None:
    ax.set_facecolor(SURFACE)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=INK_2, length=0, labelsize=8.5)
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)


def save(fig, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=200, facecolor=SURFACE, bbox_inches="tight")
    plt.close(fig)
    print(f"gerado: {path.relative_to(ROOT)}")


def legend_top(ax, **kwargs) -> None:
    ax.legend(
        frameon=False,
        fontsize=8,
        labelcolor=INK_2,
        loc="lower left",
        bbox_to_anchor=(0, 1.0),
        **kwargs,
    )


def load_runs() -> list[dict]:
    runs = []
    for path in sorted(RESULTS.glob("comparison/*/run.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        data["_dir"] = path.parent
        runs.append(data)
    return runs


def fig_metrics(run: dict, out: Path) -> None:
    approaches = run["approaches"]
    keys = run_keys(run)
    series = {
        "F1 de tokens": [approaches[k]["f1_tokens"] for k in keys],
        "Cobertura de\nconceitos": [approaches[k]["concept_coverage"] for k in keys],
        "Inconsistência\n(heurística; menor\né melhor)": [
            approaches[k]["inconsistency_rate"] for k in keys
        ],
        "F1 de abstenção": [approaches[k]["abstention_f1"] for k in keys],
    }
    names = list(series)
    fig, ax = plt.subplots(figsize=(6.8 if len(keys) <= 3 else 7.6, 3.5), facecolor=SURFACE)
    style(ax)
    width = 0.24 if len(keys) <= 3 else 0.19
    labels = [LABEL_OF[k] for k in keys]
    colors = [COLOR_OF[k] for k in keys]
    for i, (label, color) in enumerate(zip(labels, colors, strict=True)):
        xs = [g + (i - (len(keys) - 1) / 2) * (width + 0.03) for g in range(len(names))]
        scores = [series[name][i] for name in names]
        heights = [100 * score if score is not None else 0 for score in scores]
        bars = ax.bar(xs, heights, width, color=color, label=label, edgecolor=SURFACE)
        for bar, score in zip(bars, scores, strict=True):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 1.2,
                pct(bar.get_height()) if score is not None else "—",
                ha="center",
                va="bottom",
                fontsize=7.5 if len(keys) <= 3 else 6.5,
                color=INK,
            )
    ax.set_xticks(range(len(names)), names)
    ax.set_ylim(0, 100)
    ax.set_yticks(range(0, 101, 20), [f"{v}%" for v in range(0, 101, 20)])
    legend_top(ax, ncol=len(keys))
    save(fig, out / "fig1-metricas.png")


def fig_audit(run: dict, out: Path) -> None:
    """Alucinações confirmadas pela revisão, separadas do que a heurística sinalizou."""
    keys = [k for k in run_keys(run) if run["approaches"][k].get("audit")]
    audit = [run["approaches"][k]["audit"] for k in keys]
    cases = run["cases"]
    fig, ax = plt.subplots(figsize=(6.8, 3.4), facecolor=SURFACE)
    style(ax)
    tops = []
    for i, (info, color) in enumerate(zip(audit, [COLOR_OF[k] for k in keys], strict=True)):
        confirmed_flagged = info["flagged"] - info["false_positives"]
        missed = info["confirmed"] - confirmed_flagged  # confirmadas que a heurística não viu
        false_pos = info["false_positives"]
        segments = [
            (confirmed_flagged, {"alpha": 1.0, "hatch": ""}, "white"),
            (missed, {"alpha": 0.7, "hatch": "xxx"}, "white"),
            (false_pos, {"alpha": 0.3, "hatch": "///"}, INK),
        ]
        bottom = 0
        for count, kwargs, text_color in segments:
            if count <= 0:
                continue
            ax.bar(
                i,
                count,
                0.5,
                bottom=bottom,
                color=color,
                edgecolor=SURFACE,
                linewidth=1.5,
                **kwargs,
            )
            ax.text(
                i,
                bottom + count / 2,
                str(count),
                ha="center",
                va="center",
                fontsize=9,
                color=INK if kwargs["hatch"] == "xxx" else text_color,
                fontweight="bold",
                bbox=(
                    {"facecolor": SURFACE, "edgecolor": "none", "pad": 1.2}
                    if kwargs["hatch"] == "xxx"
                    else None
                ),
            )
            bottom += count
        tops.append(bottom)
        ax.text(
            i,
            bottom + 0.5,
            f"Taxa auditada: {pct(info['confirmed'] / cases * 100)}",
            ha="center",
            va="bottom",
            fontsize=8.5,
            color=INK,
            fontweight="bold",
        )
    ax.set_xticks(range(len(keys)), [LABEL_OF[k] for k in keys])
    ax.set_ylim(0, max(tops) + 4)
    ax.set_yticks(range(0, max(tops) + 1, 5))
    ax.set_ylabel(f"Casos (de {cases})", color=INK_2, fontsize=8.5)
    handles = [
        plt.Rectangle((0, 0), 1, 1, color=INK_2, label="Confirmada e sinalizada pela heurística"),
        plt.Rectangle(
            (0, 0),
            1,
            1,
            facecolor=INK_2,
            alpha=0.7,
            hatch="xxx",
            edgecolor=SURFACE,
            label="Confirmada, mas a heurística não sinalizou",
        ),
        plt.Rectangle(
            (0, 0),
            1,
            1,
            facecolor=GRID,
            hatch="///",
            edgecolor=INK_2,
            label="Falso positivo da heurística",
        ),
    ]
    ax.legend(
        handles=handles,
        ncol=1,
        frameon=False,
        fontsize=8,
        labelcolor=INK_2,
        loc="upper left",
        bbox_to_anchor=(1.01, 1.0),
    )
    save(fig, out / "fig2-alucinacao-auditada.png")


def fig_latency(run: dict, out: Path) -> None:
    keys = run_keys(run)
    values = [run["approaches"][k]["latency_ms"] for k in keys]
    fig, ax = plt.subplots(figsize=(6.8, 0.55 * len(keys) + 0.25), facecolor=SURFACE)
    style(ax, grid_axis="x")
    ypos = list(range(len(keys)))[::-1]
    for y, value, color in zip(ypos, values, [COLOR_OF[k] for k in keys], strict=True):
        ax.barh(y, value, 0.5, color=color, edgecolor=SURFACE)
        ax.text(
            value + max(values) * 0.01,
            y,
            f"{value:,} ms".replace(",", "."),
            va="center",
            fontsize=8.5,
            color=INK,
        )
    ax.set_yticks(ypos, [LABEL_OF[k] for k in keys])
    ax.set_xlim(0, max(values) * 1.25)
    where = "modelo na nuvem" if not run["model"].startswith("ollama/") else "execução local"
    ax.set_xlabel(
        f"Latência média por resposta (ms); {run['model']}, {where}",
        color=INK_2,
        fontsize=8.5,
    )
    save(fig, out / "fig3-latencia.png")


def fig_across_runs(runs: list[dict], out: Path) -> None:
    """Mesmas métricas em execuções diferentes, para mostrar a variação entre elas."""
    panels = [
        ("concept_coverage", "Cobertura de conceitos"),
        ("inconsistency_rate", "Inconsistência (heurística)"),
        ("f1_tokens", "F1 de tokens"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(7.4, 3.2), facecolor=SURFACE, sharey=True)
    width = min(0.34, 0.8 / len(runs))
    hatches = ["", "///", "xxx", "..."]
    for ax, (metric, title) in zip(axes, panels, strict=True):
        style(ax)
        for j, run in enumerate(runs):
            xs = [g + (j - (len(runs) - 1) / 2) * (width + 0.03) for g in range(3)]
            for x, key, color in zip(xs, KEYS, COLORS, strict=True):
                score = run["approaches"][key][metric]
                if score is None:
                    ax.text(x, 1.5, "—", ha="center", fontsize=7.5, color=INK)
                    continue
                value = 100 * score
                ax.bar(
                    x,
                    value,
                    width,
                    color=color,
                    alpha=1.0 if j == 0 else 0.5,
                    edgecolor=SURFACE,
                    hatch=hatches[j % len(hatches)],
                )
                ax.text(x, value + 1.5, f"{value:.0f}", ha="center", fontsize=7.5, color=INK)
        ax.set_title(title, fontsize=8.5, color=INK, loc="left")
        ax.set_xticks(range(3), ["LLM\npura", "RAG\ningênuo", "Trokim"], fontsize=8)
        ax.set_ylim(0, 100)
    axes[0].set_yticks(range(0, 101, 20), [f"{v}%" for v in range(0, 101, 20)])
    handles = [
        plt.Rectangle(
            (0, 0),
            1,
            1,
            facecolor=INK_2,
            alpha=1.0 if j == 0 else 0.5,
            hatch=hatches[j % len(hatches)],
            edgecolor=SURFACE,
            label=run["run_id"],
        )
        for j, run in enumerate(runs)
    ]
    fig.legend(
        handles=handles,
        ncol=len(runs),
        frameon=False,
        fontsize=8,
        labelcolor=INK_2,
        loc="lower left",
        bbox_to_anchor=(0.06, 0.96),
    )
    save(fig, out / "fig-variacao-entre-execucoes.png")


SCENARIO_NAMES = {
    "evidencia": "Evidência",
    "calculo": "Cálculo",
    "evidencia_calculo": "Evidência\n+ cálculo",
    "armadilha": "Armadilha\n(livre)",
}


def fig_scenarios(report: dict, out: Path) -> None:
    """Desfecho dos 20 cenários por categoria (respondida, abstenção, rejeição)."""
    by_category = report["free"]["by_category"]
    categories = list(SCENARIO_NAMES)
    outcomes = [
        ("answered", "Respondida", BLUE),
        ("abstained", "Abstenção (Research)", ORANGE),
        ("rejected", "Retida (Validation)", AQUA),
    ]
    fig, ax = plt.subplots(figsize=(6.8, 3.2), facecolor=SURFACE)
    style(ax)
    for x, category in enumerate(categories):
        bottom = 0
        for key, _, color in outcomes:
            count = by_category[category][key]
            if count:
                ax.bar(x, count, 0.5, bottom=bottom, color=color, edgecolor=SURFACE, linewidth=2)
                ax.text(
                    x,
                    bottom + count / 2,
                    str(count),
                    ha="center",
                    va="center",
                    fontsize=9,
                    color=INK,
                    fontweight="bold",
                    bbox={"facecolor": SURFACE, "edgecolor": "none", "pad": 1.0},
                )
                bottom += count
        row = by_category[category]
        note = f"esperado: {row['status_ok']}/{row['cases']}"
        if row["numbers_expected"]:
            note += f"\nnúmeros: {row['numbers_reproduced']}/{row['numbers_expected']}"
        ax.text(x, bottom + 0.15, note, ha="center", va="bottom", fontsize=7.5, color=INK_2)
    ax.set_xticks(range(len(categories)), [SCENARIO_NAMES[c] for c in categories])
    ax.set_ylim(0, 7.2)
    ax.set_yticks(range(0, 6))
    ax.set_ylabel("Cenários (de 5)", color=INK_2, fontsize=8.5)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c, label=label) for _, label, c in outcomes]
    ax.legend(
        handles=handles,
        ncol=3,
        frameon=False,
        fontsize=8,
        labelcolor=INK_2,
        loc="lower left",
        bbox_to_anchor=(0, 1.0),
    )
    save(fig, out / "fig4-multiagente-cenarios.png")


def fig_agent_latency(report: dict, run_id: str, out: Path) -> None:
    """Latência média de cada agente quando ele roda (passos pulados não entram)."""
    names = {
        "research": "Research",
        "analysis": "Analysis",
        "communication": "Communication",
        "validation": "Validation",
    }
    latency = report["free"]["latency_by_agent_ms"]
    agents = [a for a in names if latency.get(a) is not None]
    values = [latency[a] for a in agents]
    fig, ax = plt.subplots(figsize=(6.8, 0.5 * len(agents) + 0.4), facecolor=SURFACE)
    style(ax, grid_axis="x")
    ypos = list(range(len(agents)))[::-1]
    for y, value in zip(ypos, values, strict=True):
        ax.barh(y, value, 0.5, color=YELLOW, edgecolor=SURFACE)
        ax.text(
            value + max(values) * 0.01,
            y,
            f"{value:,.0f} ms".replace(",", "."),
            va="center",
            fontsize=8.5,
            color=INK,
        )
    ax.set_yticks(ypos, [names[a] for a in agents])
    ax.set_xlim(0, max(values) * 1.25)
    ax.set_xlabel(f"Latência média por passo (ms); execução {run_id}", color=INK_2, fontsize=8.5)
    save(fig, out / "fig5-latencia-por-agente.png")


def fig_week2_targets(out: Path) -> None:
    baseline = json.loads((RESULTS / "baseline.json").read_text(encoding="utf-8"))["metrics"]
    current = json.loads((RESULTS / "current.json").read_text(encoding="utf-8"))["metrics"]
    names = list(WEEK2_NAMES)[::-1]
    fig, ax = plt.subplots(figsize=(6.8, 3.0), facecolor=SURFACE)
    style(ax, grid_axis="x")
    for y, metric in enumerate(names):
        now, before = 100 * current[metric], 100 * baseline[metric]
        target = 100 * WEEK2_TARGETS[metric]
        ax.barh(y + 0.17, now, 0.3, color=BLUE, edgecolor=SURFACE, label="Atual")
        ax.barh(
            y - 0.17,
            before,
            0.3,
            color=BLUE,
            alpha=0.35,
            hatch="///",
            edgecolor=SURFACE,
            label="Baseline (sem política de escopo)",
        )
        ax.text(
            1.2,
            y + 0.17,
            pct(now, 2),
            ha="left",
            va="center",
            fontsize=8,
            color="white",
            fontweight="bold",
        )
        ax.text(1.2, y - 0.17, pct(before, 2), ha="left", va="center", fontsize=8, color=INK)
        ax.plot([target, target], [y - 0.38, y + 0.38], color=INK, linewidth=1.6)
        ax.text(
            target + 0.5, y + 0.42, f"meta {pct(target, 0)}", fontsize=7.5, color=INK_2, va="center"
        )
    ax.set_yticks(range(len(names)), [WEEK2_NAMES[m] for m in names])
    ax.set_xlim(0, 108)
    ax.set_xticks(range(0, 101, 20), [f"{v}%" for v in range(0, 101, 20)])
    handles, labels = ax.get_legend_handles_labels()
    unique = dict(zip(labels, handles, strict=True))
    ax.legend(
        unique.values(),
        unique.keys(),
        ncol=2,
        frameon=False,
        fontsize=8,
        labelcolor=INK_2,
        loc="lower left",
        bbox_to_anchor=(0, 1.0),
    )
    save(fig, out / "fig-metas.png")


def fig_alpha(out: Path) -> None:
    data = json.loads((RESULTS / "alpha_calibration.json").read_text(encoding="utf-8"))
    alphas = data["alpha"]
    recall = [100 * v for v in data["recall_at_3"]]
    grounded = [100 * v for v in data["grounded_accuracy"]]
    fig, ax = plt.subplots(figsize=(6.8, 3.0), facecolor=SURFACE)
    style(ax)
    for values, others, color, label in (
        (recall, grounded, BLUE, "Recall@3"),
        (grounded, recall, ORANGE, "Resposta fundamentada"),
    ):
        ax.plot(
            alphas,
            values,
            color=color,
            linewidth=2,
            marker="o",
            markersize=7,
            markeredgecolor=SURFACE,
            markeredgewidth=1.5,
            label=label,
        )
        for x, v, other in zip(alphas, values, others, strict=True):
            ax.text(
                x,
                v + 0.9 if v >= other else v - 1.9,
                pct(v, 2),
                ha="center",
                fontsize=7.5,
                color=INK,
                bbox={"facecolor": SURFACE, "edgecolor": "none", "pad": 0.6},
            )
    chosen = data["chosen_alpha"]
    ax.axvline(chosen, color=INK_2, linewidth=0.9, linestyle=(0, (4, 3)))
    ax.text(
        chosen + 0.01,
        83.6,
        f"α = {chosen:g}".replace(".", ",") + " (escolhido)",
        fontsize=8,
        color=INK_2,
        va="bottom",
    )
    ax.set_xticks(alphas, ["0\n(só TF-IDF)", "0,3", "0,5", "0,7", "1\n(só embeddings)"])
    ax.set_ylim(83, 102)
    ax.set_yticks(range(84, 101, 4), [f"{v}%" for v in range(84, 101, 4)])
    ax.set_xlabel(
        "Peso da similaridade densa (α); eixo vertical começa em 83%", color=INK_2, fontsize=8.5
    )
    legend_top(ax, ncol=2)
    save(fig, out / "fig-calibracao-alpha.png")


CHAT_BEHAVIORS = {
    "answer": "Resposta esperada",
    "clarify": "Esclarecer\n(período ambíguo)",
    "abstain": "Abster\n(dado ausente)",
}
CHAT_TOPICS = {
    "conta": "Conta",
    "dono": "Dono",
    "periodo": "Período",
    "periodo_ambiguo": "Período\nambíguo",
    "fatura": "Fatura",
    "parcelas": "Parcelas",
    "dividas": "Dívidas",
    "comparacao": "Comparação",
    "dado_ausente": "Dado\nausente",
}


def chat_scenario_map() -> dict:
    path = ROOT / "research/rag_benchmark/questions_chat_dados.json"
    if not path.exists():
        return {}
    return {question["id"]: question for question in json.loads(path.read_text(encoding="utf-8"))}


def fig_chat_outcomes(record: dict, readings: list, questions: dict, out: Path) -> None:
    """Desfecho por comportamento esperado, com denominadores de cada grupo."""
    groups = {}
    for reading in readings:
        question = questions.get(reading["id"], {})
        behavior = question.get(
            "behavior",
            "answer" if not reading["metrics"].get("abstention_expected") else "clarify",
        )
        status = reading.get("response", {}).get("status", "technical_failure")
        ok = (
            reading["metrics"].get("numeric_case_correct")
            if behavior == "answer"
            else reading["metrics"].get("abstention_correct")
        )
        groups.setdefault(
            behavior, {"answered": 0, "abstained": 0, "technical": 0, "ok": 0, "n": 0}
        )
        groups[behavior]["n"] += 1
        groups[behavior]["ok"] += bool(ok)
        if reading["metrics"].get("technical_failure") or status == "technical_failure":
            groups[behavior]["technical"] += 1
        elif status == "answered":
            groups[behavior]["answered"] += 1
        else:
            groups[behavior]["abstained"] += 1
    behaviors = [b for b in CHAT_BEHAVIORS if b in groups] + [
        b for b in groups if b not in CHAT_BEHAVIORS
    ]
    segments = [
        ("answered", "Respondida", BLUE),
        ("abstained", "Absteve-se", ORANGE),
        ("technical", "Falha técnica", "#b02030"),
    ]
    fig, ax = plt.subplots(figsize=(6.8, 3.2), facecolor=SURFACE)
    style(ax)
    for x, behavior in enumerate(behaviors):
        group = groups[behavior]
        bottom = 0
        for key, _, color in segments:
            if group[key]:
                ax.bar(
                    x, group[key], 0.5, bottom=bottom, color=color, edgecolor=SURFACE, linewidth=2
                )
                ax.text(
                    x,
                    bottom + group[key] / 2,
                    str(group[key]),
                    ha="center",
                    va="center",
                    fontsize=9,
                    color=INK,
                    fontweight="bold",
                    bbox={"facecolor": SURFACE, "edgecolor": "none", "pad": 1.0},
                )
                bottom += group[key]
        ax.text(
            x,
            bottom + 0.1,
            f"correto: {group['ok']}/{group['n']}",
            ha="center",
            va="bottom",
            fontsize=8,
            color=INK_2,
        )
    ax.set_xticks(
        range(len(behaviors)),
        [f"{CHAT_BEHAVIORS.get(b, b)}\n(de {groups[b]['n']})" for b in behaviors],
    )
    ax.set_ylim(0, max(groups[b]["n"] for b in behaviors) + 2)
    ax.set_ylabel("Cenários", color=INK_2, fontsize=8.5)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c, label=label) for _, label, c in segments]
    ax.legend(
        handles=handles,
        ncol=3,
        frameon=False,
        fontsize=8,
        labelcolor=INK_2,
        loc="lower left",
        bbox_to_anchor=(0, 1.0),
    )
    save(fig, out / "fig1-chat-dados-desfechos.png")


def fig_chat_numbers(record: dict, readings: list, questions: dict, out: Path) -> None:
    """Acerto numérico, números inventados e bloqueios do Validation (metas zeradas)."""
    metrics = record.get("metrics", {})
    n_answer = (
        sum(
            1
            for r in readings
            if questions.get(r["id"], {}).get(
                "behavior",
                "answer" if not r["metrics"].get("abstention_expected") else "clarify",
            )
            == "answer"
        )
        if readings
        else record.get("scenarios", 0) - metrics.get("abstention_expected", 0)
    )
    items = [
        ("Números corretos", metrics.get("numeric_correct", 0), metrics.get("numeric_expected", 0)),
        ("Cenários com todos\nos números", metrics.get("numeric_case_correct", 0), n_answer),
        (
            "Abstenções corretas",
            metrics.get("abstention_correct", 0),
            metrics.get("abstention_expected", 0),
        ),
        ("Inventados no rascunho\n(meta 0)", metrics.get("raw_model_invented_numbers", 0), None),
        ("Inventados na resposta\n(meta 0)", metrics.get("final_invented_numbers", 0), None),
        (
            "Bloqueios\nNUMBER_NOT_SUPPORTED",
            metrics.get("validation_number_not_supported", 0),
            None,
        ),
        ("Bloqueios\nCALCULATION_MISSING", metrics.get("validation_calculation_missing", 0), None),
        ("Falhas técnicas", metrics.get("technical_failure", 0), None),
    ]
    items = [(name, value, den) for name, value, den in items if value or den]
    fig, ax = plt.subplots(figsize=(6.8, 0.5 * len(items) + 0.6), facecolor=SURFACE)
    style(ax, grid_axis="x")
    ypos = list(range(len(items)))[::-1]
    colors = [BLUE if den else "#b02030" for _, _, den in items]
    ceiling = max([den or value for _, value, den in items] + [1])
    for y, (name, value, den), color in zip(ypos, items, colors, strict=True):
        ax.barh(y, value, 0.55, color=color, edgecolor=SURFACE)
        label = f"{value}/{den}" if den else f"{value} (meta 0)" if "meta 0" in name else str(value)
        ax.text(value + ceiling * 0.01, y, label, va="center", fontsize=8.5, color=INK)
    ax.set_yticks(ypos, [name for name, _, _ in items])
    ax.set_xlim(0, ceiling * 1.2)
    ax.set_xlabel(
        f"Ocorrências em {record.get('scenarios', len(readings))} cenários; "
        f"{record.get('model', 'modelo desconhecido')}",
        color=INK_2,
        fontsize=8.5,
    )
    save(fig, out / "fig2-chat-dados-numeros.png")


def fig_chat_latency(record: dict, readings: list, questions: dict, out: Path) -> None:
    """Tempo de ponta a ponta por cenário, colorido pelo desfecho."""
    order = sorted(readings, key=lambda r: r["id"])
    colors = []
    for reading in order:
        if reading["metrics"].get("technical_failure"):
            colors.append("#b02030")
        elif reading.get("response", {}).get("status") == "answered":
            colors.append(BLUE)
        else:
            colors.append(ORANGE)
    values = [reading.get("elapsed_ms", 0) for reading in order]
    fig, ax = plt.subplots(figsize=(6.8, 0.32 * len(order) + 0.8), facecolor=SURFACE)
    style(ax, grid_axis="x")
    ypos = list(range(len(order)))[::-1]
    ax.barh(ypos, values, 0.6, color=colors, edgecolor=SURFACE)
    ax.set_yticks(ypos, [r["id"] for r in order])
    for y, value in zip(ypos, values, strict=True):
        ax.text(
            value + max(values, default=1) * 0.01,
            y,
            f"{value:,} ms".replace(",", "."),
            va="center",
            fontsize=7,
            color=INK,
        )
    ax.set_xlim(0, max(values, default=1) * 1.2)
    ax.set_xlabel(
        f"Latência por cenário (ms); {record.get('model', 'modelo desconhecido')}, "
        f"execução {record.get('run', '')}",
        color=INK_2,
        fontsize=8.5,
    )
    handles = [
        plt.Rectangle((0, 0), 1, 1, color=BLUE, label="Respondida"),
        plt.Rectangle((0, 0), 1, 1, color=ORANGE, label="Absteve-se"),
        plt.Rectangle((0, 0), 1, 1, color="#b02030", label="Falha técnica"),
    ]
    ax.legend(
        handles=handles,
        ncol=3,
        frameon=False,
        fontsize=8,
        labelcolor=INK_2,
        loc="lower left",
        bbox_to_anchor=(0, 1.0),
    )
    save(fig, out / "fig3-chat-dados-latencia.png")


def chat_dados_charts(results: Path = RESULTS, out_base: Path | None = None) -> None:
    out_base = out_base or ROOT / "docs/assets/chat_dados"
    questions = chat_scenario_map()
    for path in sorted(results.glob("chat_dados/*/run.json")):
        record = json.loads(path.read_text(encoding="utf-8"))
        readings_path = path.parent / "readings.json"
        readings = (
            json.loads(readings_path.read_text(encoding="utf-8")) if readings_path.exists() else []
        )
        out = out_base / path.parent.name
        if readings:
            fig_chat_outcomes(record, readings, questions, out)
            fig_chat_latency(record, readings, questions, out)
        fig_chat_numbers(record, readings, questions, out)


def main() -> None:
    plt.rcParams["font.family"] = "DejaVu Sans"
    runs = load_runs()
    for run in runs:
        out = OUT_DIR / run["run_id"]
        fig_metrics(run, out)
        fig_latency(run, out)
        if run.get("audit"):
            fig_audit(run, out)
    historical_runs = [
        run for run in runs if run["model"] == REFERENCE_MODEL and run["date"] <= "2026-11-19"
    ]
    if len(historical_runs) > 1:
        fig_across_runs(historical_runs, OUT_DIR / "entre-execucoes")
    for path in sorted(RESULTS.glob("multiagent/*/multiagent_report.json")):
        report = json.loads(path.read_text(encoding="utf-8"))
        out = OUT_DIR / path.parent.name
        fig_scenarios(report, out)
        fig_agent_latency(report, path.parent.name, out)
    fig_week2_targets(OUT_DIR / "semana2")
    fig_alpha(OUT_DIR / "semana2")
    chat_dados_charts()


if __name__ == "__main__":
    main()
