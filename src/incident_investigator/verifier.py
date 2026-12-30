"""Check that a diagnosis is supported by the tool outputs it cites.

This is a grounding check only: it proves that quoted evidence really appears in
the named tool output. It does not prove that the evidence implies the root cause.
"""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Evidence:
    call_id: str  # which tool call the quote came from
    quote: str  # text copied from that tool's output


@dataclass(frozen=True)
class Diagnosis:
    root_cause: str
    evidence: tuple[Evidence, ...] = ()


@dataclass(frozen=True)
class Verdict:
    accepted: bool
    root_cause: str | None  # None means the agent abstains
    problems: list[str] = field(default_factory=list)


def _normalise(text: str) -> str:
    return " ".join(text.split())


def verify(diagnosis: Diagnosis, tool_outputs: dict[str, str], min_quote_chars: int = 12) -> Verdict:
    """Accept the diagnosis only if every cited quote is found in its tool output."""
    problems = []
    if not diagnosis.evidence:
        problems.append("no evidence cited")
    for item in diagnosis.evidence:
        quote = _normalise(item.quote)
        if item.call_id not in tool_outputs:
            problems.append(f"{item.call_id}: unknown tool call")
        elif len(quote) < min_quote_chars:
            problems.append(f"{item.call_id}: quote too short to be evidence")
        elif quote not in _normalise(tool_outputs[item.call_id]):
            problems.append(f"{item.call_id}: quote not found in tool output")
    accepted = not problems
    return Verdict(accepted, diagnosis.root_cause if accepted else None, problems)
