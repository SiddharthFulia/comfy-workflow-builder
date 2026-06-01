from __future__ import annotations

from comfy_wb.graph.node import Node


def vae_decode(wf, *, samples: list, vae: list) -> Node:
    """Append a `VAEDecode` node."""
    return wf._add("VAEDecode", {"samples": samples, "vae": vae})
