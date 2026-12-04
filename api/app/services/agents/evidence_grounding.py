"""Validação determinística de ancoragem literal e paráfrase verificada em evidências."""

import re
import unicodedata
from collections.abc import Sequence
from typing import Literal

from app.domain.agents import CalculationResult
from app.domain.models import EvidenceChunk

DraftForm = Literal["literal", "paraphrase"]

_SEPARATORS = re.compile(r"^[\s,;:|•–—*-]+")
_CITATION_RE = re.compile(r"\[(\d+(?:\s*[,-]\s*\d+)*)\]")
_NAMED_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^\)]+)\)")
_STANDALONE_CITATION_RE = re.compile(r"^\[\d+(?:\s*[,-]\s*\d+)*\]$")
_BULLET_PREFIX_RE = re.compile(r"^\s*(?:[-*•–—]|\d+[.)])\s+")
_WORD_RE = re.compile(r"[a-z]{3,}")

_STOPWORDS = frozenset(
    {
        "ainda",
        "alem",
        "aos",
        "ate",
        "com",
        "como",
        "das",
        "dos",
        "ela",
        "elas",
        "ele",
        "eles",
        "entre",
        "era",
        "essa",
        "esse",
        "esta",
        "este",
        "foi",
        "foram",
        "isso",
        "isto",
        "mais",
        "mas",
        "menos",
        "muito",
        "muita",
        "nao",
        "nas",
        "nos",
        "onde",
        "para",
        "pela",
        "pelas",
        "pelo",
        "pelos",
        "pode",
        "podem",
        "por",
        "qual",
        "quais",
        "quando",
        "que",
        "quem",
        "sao",
        "sem",
        "ser",
        "seu",
        "seus",
        "sim",
        "sobre",
        "sua",
        "suas",
        "tambem",
        "tem",
        "ter",
        "uma",
        "umas",
        "uns",
    }
)

_ASSUMPTIONS_HEADER = "Premissas e limitações:"
_ASSUMPTIONS_QUESTION = "Você pode esclarecer essas premissas ou fornecer os dados indicados?"


def _normalize_ascii(text: str) -> str:
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii").lower()


def _content_stems(text: str) -> set[str]:
    cleaned = _NAMED_LINK_RE.sub(r" \1 ", _CITATION_RE.sub(" ", text))
    words = _WORD_RE.findall(_normalize_ascii(cleaned))
    return {w[:5] if len(w) >= 5 else w for w in words if w not in _STOPWORDS}


def evidence_sentences(evidence: EvidenceChunk) -> list[str]:
    content = " ".join(evidence.content.split())
    return re.split(r"(?<=[.!?])\s+", content) if content else []


def evidence_forms(
    evidence: EvidenceChunk, index: int, *, allow_paraphrase: bool = True
) -> dict[str, DraftForm]:
    del allow_paraphrase
    return {f"{sentence} [{index}]": "literal" for sentence in evidence_sentences(evidence)}


def calculation_lines(calculations: Sequence[CalculationResult]) -> list[str]:
    return [
        f"{calc.label} ({calc.key}): {calc.value}{' ' + calc.unit if calc.unit else ''} "
        f"[Fonte auditável: {calc.source}]"
        for calc in calculations
    ]


def _is_literal_draft(
    draft: str,
    evidences: Sequence[EvidenceChunk],
    calculations: Sequence[CalculationResult],
    assumptions: Sequence[str] = (),
) -> bool:
    claims = {
        line
        for index, evidence in enumerate(evidences, 1)
        for line in evidence_forms(evidence, index)
    }
    required = [" ".join(line.split()) for line in calculation_lines(calculations)]
    assumption_lines = {" ".join(a.split()) for a in assumptions if a.strip()}
    if assumption_lines:
        assumption_lines.add(_ASSUMPTIONS_HEADER)
        assumption_lines.add(_ASSUMPTIONS_QUESTION)

    remaining = " ".join(draft.split())
    matched_evidence = False
    while remaining:
        remaining = _SEPARATORS.sub("", remaining)
        if not remaining:
            break
        line = next((item for item in required if remaining.startswith(item)), None)
        if line:
            required.remove(line)
        else:
            line = next((item for item in claims if remaining.startswith(item)), None)
            if line:
                claims.remove(line)
                matched_evidence = True
            else:
                line = next((item for item in assumption_lines if remaining.startswith(item)), None)
                if line is None:
                    return False
        remaining = remaining[len(line) :]
    if required or (evidences and not matched_evidence):
        return False
    return bool(matched_evidence or calculations or assumptions)


def _split_segments(draft: str) -> list[str]:
    segments: list[str] = []
    for raw_line in draft.splitlines():
        line = _BULLET_PREFIX_RE.sub("", raw_line.strip())
        if not line:
            continue
        for part in re.split(r"(?<=[.!?])\s+", line):
            part = part.strip()
            if not part:
                continue
            if _STANDALONE_CITATION_RE.fullmatch(part) and segments:
                segments[-1] = f"{segments[-1]} {part}"
            else:
                segments.append(part)
    return segments


def _citation_indices(segment: str) -> list[int]:
    indices: list[int] = []
    for group in _CITATION_RE.findall(segment):
        for token in re.split(r"[,-]", group):
            token = token.strip()
            if token.isdigit():
                indices.append(int(token))
    return indices


def _matches_calculation(segment: str, calculations: Sequence[CalculationResult]) -> bool:
    if not calculations:
        return False
    norm_seg = _normalize_ascii(segment)
    seg_stems = _content_stems(segment)
    for calc in calculations:
        if f"fonte auditavel: {_normalize_ascii(calc.source)}" in norm_seg:
            return True
        calc_stems = _content_stems(f"{calc.label} {calc.key}")
        val_str = str(calc.value).replace(".", ",")
        if (calc_stems and len(seg_stems & calc_stems) >= 1) and (
            str(calc.value) in segment or val_str in segment
        ):
            return True
    return False


def _matches_assumption(segment: str, assumptions: Sequence[str]) -> bool:
    if not assumptions:
        return False
    stripped = segment.strip()
    if stripped in {_ASSUMPTIONS_HEADER, _ASSUMPTIONS_QUESTION}:
        return True
    seg_stems = _content_stems(segment)
    if not seg_stems:
        return False
    for assumption in assumptions:
        a_stems = _content_stems(assumption)
        if a_stems and len(seg_stems & a_stems) >= min(2, len(seg_stems)):
            return True
    return False


def grounded_draft_form(
    draft: str,
    evidences: Sequence[EvidenceChunk],
    calculations: Sequence[CalculationResult],
    assumptions: Sequence[str] = (),
) -> DraftForm | None:
    """Valida se o rascunho é reprodução literal ou paráfrase verificada nas fontes/cálculos."""
    if not draft or not draft.strip():
        return None
    if _is_literal_draft(draft, evidences, calculations, assumptions):
        return "literal"

    segments = _split_segments(draft)
    if not segments:
        return None

    if not evidences and not calculations and not assumptions:
        return None

    evidence_stems = [_content_stems(ev.content) for ev in evidences]
    evidence_urls = {ev.source_url for ev in evidences if ev.source_url}
    cited_any_evidence = False

    for segment in segments:
        indices = _citation_indices(segment)
        named_links = _NAMED_LINK_RE.findall(segment)

        if not evidences:
            if indices or named_links:
                return None
            if not (
                _matches_calculation(segment, calculations)
                or _matches_assumption(segment, assumptions)
            ):
                return None
            continue

        if indices or named_links:
            if any(idx < 1 or idx > len(evidences) for idx in indices):
                return None
            if any(url not in evidence_urls for _, url in named_links if evidence_urls):
                return None
            seg_stems = _content_stems(segment)
            if not seg_stems:
                return None
            union_stems: set[str] = set()
            for idx in indices:
                ev_stems = evidence_stems[idx - 1]
                if not (seg_stems & ev_stems):
                    return None
                union_stems.update(ev_stems)
            for label, _ in named_links:
                for ev_idx, ev in enumerate(evidences):
                    if _normalize_ascii(ev.source_name) in _normalize_ascii(label) or (
                        ev.source_url and any(ev.source_url == u for _, u in named_links)
                    ):
                        union_stems.update(evidence_stems[ev_idx])
            if len(seg_stems & union_stems) < min(2, len(seg_stems)):
                return None
            cited_any_evidence = True
        elif _matches_calculation(segment, calculations) or _matches_assumption(
            segment, assumptions
        ):
            continue
        else:
            return None

    if evidences and not cited_any_evidence:
        return None
    return "paraphrase"
