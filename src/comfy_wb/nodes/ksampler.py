from __future__ import annotations

from comfy_wb.graph.node import Node


def ksampler(
    wf,
    *,
    model: list,
    positive: list,
    negative: list,
    latent_image: list,
    seed: int = 42,
    steps: int = 20,
    cfg: float = 6.5,
    sampler_name: str = "euler",
    scheduler: str = "normal",
    denoise: float = 1.0,
) -> Node:
    """Append a `KSampler` node."""
    return wf._add(
        "KSampler",
        {
            "model": model,
            "positive": positive,
            "negative": negative,
            "latent_image": latent_image,
            "seed": seed,
            "steps": steps,
            "cfg": cfg,
            "sampler_name": sampler_name,
            "scheduler": scheduler,
            "denoise": denoise,
        },
    )
