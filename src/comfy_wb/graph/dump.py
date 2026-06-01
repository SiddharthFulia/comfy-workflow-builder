from __future__ import annotations

from typing import Iterable

from comfy_wb.graph.node import Node


def _link_summary(value) -> list[str]:
    out: list[str] = []
    if isinstance(value, list) and len(value) == 2 and isinstance(value[1], int):
        out.append(f"[{value[0]},{value[1]}]")
    elif isinstance(value, dict):
        for v in value.values():
            out.extend(_link_summary(v))
    elif isinstance(value, list):
        for v in value:
            out.extend(_link_summary(v))
    return out


def _literal_summary(inputs: dict) -> str:
    parts: list[str] = []
    for k, v in inputs.items():
        if isinstance(v, list) and len(v) == 2 and isinstance(v[1], int):
            continue
        s = repr(v)
        if len(s) > 40:
            s = s[:37] + "..."
        parts.append(f"{k}={s}")
    return ", ".join(parts)


def dump(nodes: Iterable[Node]) -> str:
    """Return a multi-line text tree describing the graph."""
    nodes = list(nodes)
    lines = [f"WF ({len(nodes)} nodes)"]
    for n in nodes:
        lits = _literal_summary(n.inputs)
        links = _link_summary(list(n.inputs.values()))
        head = f"  [{n.id}] {n.class_type}"
        if lits:
            head += f"({lits})"
        if links:
            head += "  <- " + " ".join(links)
        lines.append(head)
    return "\n".join(lines)
