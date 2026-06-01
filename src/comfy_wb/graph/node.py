from __future__ import annotations

from typing import Any, Union

from pydantic import BaseModel, ConfigDict, Field

InputValue = Union[str, int, float, bool, None, list, dict, tuple]


class Node(BaseModel):
    """A single ComfyUI graph node."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    id: str
    class_type: str
    inputs: dict[str, Any] = Field(default_factory=dict)
    _meta_title: str | None = None

    def link(self, slot: int = 0) -> list:
        """Return a `[id, slot]` link tuple referencing this node's output."""
        return [self.id, slot]

    def to_comfy(self) -> dict[str, Any]:
        """Serialize to the dict shape ComfyUI accepts."""
        out: dict[str, Any] = {
            "class_type": self.class_type,
            "inputs": _normalize_inputs(self.inputs),
        }
        if self._meta_title:
            out["_meta"] = {"title": self._meta_title}
        return out


def _normalize_inputs(d: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in d.items():
        if isinstance(v, tuple) and len(v) == 2:
            # ComfyUI rejects tuples; coerce to list.
            out[k] = [v[0], v[1]]
        else:
            out[k] = v
    return out
