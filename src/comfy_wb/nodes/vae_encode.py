from __future__ import annotations

from comfy_wb.graph.node import Node


def vae_encode(wf, *, pixels: list, vae: list) -> Node:
    """Append a `VAEEncode` node."""
    return wf._add("VAEEncode", {"pixels": pixels, "vae": vae})
