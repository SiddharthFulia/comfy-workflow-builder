from __future__ import annotations

from comfy_wb.graph.node import Node


def load_image(wf, *, image: str) -> Node:
    """Append a `LoadImage` node (slot 0 = image, slot 1 = mask)."""
    return wf._add("LoadImage", {"image": image})
