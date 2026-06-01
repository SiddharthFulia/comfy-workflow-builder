from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable


MODEL_INPUT_KEYS = {
    "ckpt_name",
    "vae_name",
    "clip_name",
    "clip_name1",
    "clip_name2",
    "lora_name",
    "llm_name",
    "iclight_model",
    "control_net_name",
    "upscale_model_name",
}


def _iter_model_refs(graph: dict[str, Any]) -> Iterable[tuple[str, str, str]]:
    for nid, node in graph.items():
        inputs = node.get("inputs", {}) if isinstance(node, dict) else {}
        for k, v in inputs.items():
            if k in MODEL_INPUT_KEYS and isinstance(v, str):
                yield nid, k, v


def list_present(models_dir: str | Path) -> set[str]:
    """Return the set of filenames present (recursively) under `models_dir`."""
    root = Path(models_dir)
    if not root.exists():
        return set()
    return {p.name for p in root.rglob("*") if p.is_file()}


def check(graph: dict[str, Any], models_dir: str | Path) -> list[tuple[str, str, str]]:
    """Return `(node_id, input_name, filename)` for every missing file."""
    present = list_present(models_dir)
    missing: list[tuple[str, str, str]] = []
    for nid, key, name in _iter_model_refs(graph):
        if name not in present:
            missing.append((nid, key, name))
    return missing
