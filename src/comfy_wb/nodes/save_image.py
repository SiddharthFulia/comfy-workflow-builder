from __future__ import annotations

from comfy_wb.graph.node import Node


def save_image(wf, *, filename_prefix: str = "ComfyUI", images: list | None = None) -> Node:
    """Append a `SaveImage` node. Defaults to the previous node's slot-0 output."""
    if images is None:
        if wf._last is None:
            raise ValueError("save_image: no previous node to wire images from")
        images = wf._last.link(0)
    return wf._add("SaveImage", {"images": images, "filename_prefix": filename_prefix})
