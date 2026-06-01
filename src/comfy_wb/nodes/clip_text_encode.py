from __future__ import annotations

from comfy_wb.graph.node import Node


def clip_text_encode(wf, *, text: str, clip: list) -> Node:
    """Append a `CLIPTextEncode` node."""
    return wf._add("CLIPTextEncode", {"text": text, "clip": clip})
