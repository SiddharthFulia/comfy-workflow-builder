from __future__ import annotations

from comfy_wb.graph.node import Node


def save_video(
    wf,
    *,
    filename: str,
    fps: int = 24,
    images: list | None = None,
) -> Node:
    """Append a `VHS_VideoCombine` node. Defaults to previous node's slot-0."""
    if images is None:
        if wf._last is None:
            raise ValueError("save_video: no previous node to wire images from")
        images = wf._last.link(0)
    return wf._add(
        "VHS_VideoCombine",
        {
            "images": images,
            "frame_rate": fps,
            "filename_prefix": filename,
            "format": "video/h264-mp4",
            "pingpong": False,
            "save_output": True,
        },
    )
