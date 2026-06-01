from __future__ import annotations

from typing import Iterable

from comfy_wb.graph.node import Node


class GraphError(ValueError):
    """Raised when a workflow graph is invalid."""


def _link_targets(value) -> Iterable[str]:
    if isinstance(value, list) and len(value) == 2 and isinstance(value[0], (str, int)):
        if isinstance(value[1], int):
            yield str(value[0])
            return
    if isinstance(value, dict):
        for v in value.values():
            yield from _link_targets(v)
    elif isinstance(value, list):
        for v in value:
            yield from _link_targets(v)


def _edges(nodes: list[Node]) -> list[tuple[str, str]]:
    edges: list[tuple[str, str]] = []
    for n in nodes:
        for v in n.inputs.values():
            for up in _link_targets(v):
                edges.append((n.id, up))
    return edges


def find_cycle(nodes: list[Node]) -> list[str] | None:
    """Return a cycle path if one exists, else None. Detects self-loops too."""
    adj: dict[str, list[str]] = {n.id: [] for n in nodes}
    for n in nodes:
        for v in n.inputs.values():
            for up in _link_targets(v):
                adj.setdefault(n.id, []).append(up)
                adj.setdefault(up, adj.get(up, []))

    WHITE, GRAY, BLACK = 0, 1, 2
    color = {nid: WHITE for nid in adj}
    parent: dict[str, str | None] = {nid: None for nid in adj}

    def dfs(start: str) -> list[str] | None:
        stack: list[tuple[str, int]] = [(start, 0)]
        while stack:
            node, i = stack[-1]
            if i == 0:
                color[node] = GRAY
            neighbors = adj.get(node, [])
            if i < len(neighbors):
                stack[-1] = (node, i + 1)
                nxt = neighbors[i]
                if nxt == node:
                    return [node, node]
                if color.get(nxt, WHITE) == GRAY:
                    cycle = [nxt, node]
                    cur = parent.get(node)
                    while cur is not None and cur != nxt:
                        cycle.append(cur)
                        cur = parent.get(cur)
                    cycle.append(nxt)
                    cycle.reverse()
                    return cycle
                if color.get(nxt, WHITE) == WHITE:
                    parent[nxt] = node
                    stack.append((nxt, 0))
            else:
                color[node] = BLACK
                stack.pop()
        return None

    for nid in adj:
        if color[nid] == WHITE:
            cyc = dfs(nid)
            if cyc:
                return cyc
    return None


def find_missing_inputs(nodes: list[Node]) -> list[tuple[str, str, str]]:
    """Return `(node_id, input_name, missing_upstream_id)` for every dangling link."""
    ids = {n.id for n in nodes}
    missing: list[tuple[str, str, str]] = []
    for n in nodes:
        for name, v in n.inputs.items():
            for up in _link_targets(v):
                if up not in ids:
                    missing.append((n.id, name, up))
    return missing


def validate(nodes: list[Node]) -> None:
    """Raise :class:`GraphError` if the graph is invalid."""
    seen: set[str] = set()
    for n in nodes:
        if n.id in seen:
            raise GraphError(f"duplicate node id: {n.id}")
        seen.add(n.id)

    missing = find_missing_inputs(nodes)
    if missing:
        details = ", ".join(f"{nid}.{inp} -> {up}" for nid, inp, up in missing)
        raise GraphError(f"missing upstream node(s): {details}")

    cyc = find_cycle(nodes)
    if cyc:
        raise GraphError("cycle detected: " + " -> ".join(cyc))
