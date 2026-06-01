from __future__ import annotations

import json
from typing import Any

from comfy_wb.graph.dump import dump
from comfy_wb.graph.ids import IdAllocator
from comfy_wb.graph.node import Node
from comfy_wb.graph.validate import validate


class WF:
    """Fluent workflow graph. `build()` returns a dict ready for ComfyUI's `/prompt`."""

    def __init__(self) -> None:
        self._ids = IdAllocator()
        self._nodes: list[Node] = []
        # `_last` lets sub-graph builders chain off the previous step.
        self._last: Node | None = None

    def _add(self, class_type: str, inputs: dict[str, Any] | None = None) -> Node:
        node = Node(id=self._ids.next(), class_type=class_type, inputs=inputs or {})
        self._nodes.append(node)
        self._last = node
        return node

    @property
    def nodes(self) -> list[Node]:
        return list(self._nodes)

    @property
    def last(self) -> Node | None:
        return self._last

    def by_class(self, class_type: str) -> list[Node]:
        return [n for n in self._nodes if n.class_type == class_type]

    def load_image(self, image: str) -> "WF":
        from comfy_wb.nodes.load_image import load_image

        load_image(self, image=image)
        return self

    def save_image(self, filename_prefix: str = "ComfyUI") -> "WF":
        from comfy_wb.nodes.save_image import save_image

        save_image(self, filename_prefix=filename_prefix)
        return self

    def save_video(self, filename: str, fps: int = 24) -> "WF":
        from comfy_wb.nodes.save_video import save_video

        save_video(self, filename=filename, fps=fps)
        return self

    def clip_text(self, text: str, clip_link: list) -> Node:
        from comfy_wb.nodes.clip_text_encode import clip_text_encode

        return clip_text_encode(self, text=text, clip=clip_link)

    def ksampler(
        self,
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
        from comfy_wb.nodes.ksampler import ksampler

        return ksampler(
            self,
            model=model,
            positive=positive,
            negative=negative,
            latent_image=latent_image,
            seed=seed,
            steps=steps,
            cfg=cfg,
            sampler_name=sampler_name,
            scheduler=scheduler,
            denoise=denoise,
        )

    def vae_decode(self, samples: list, vae: list) -> Node:
        from comfy_wb.nodes.vae_decode import vae_decode

        return vae_decode(self, samples=samples, vae=vae)

    def vae_encode(self, pixels: list, vae: list) -> Node:
        from comfy_wb.nodes.vae_encode import vae_encode

        return vae_encode(self, pixels=pixels, vae=vae)

    def wan_i2v(self, *, prompt: str, motion: float = 0.5, frames: int = 49, **kw) -> "WF":
        from comfy_wb.builders.wan_i2v import wan_i2v

        return wan_i2v(self, prompt=prompt, motion=motion, frames=frames, **kw)

    def wan_22(self, *, prompt: str, motion: float = 0.5, frames: int = 49, **kw) -> "WF":
        from comfy_wb.builders.wan_22 import wan_22

        return wan_22(self, prompt=prompt, motion=motion, frames=frames, **kw)

    def hunyuan(self, *, prompt: str, frames: int = 49, **kw) -> "WF":
        from comfy_wb.builders.hunyuan import hunyuan

        return hunyuan(self, prompt=prompt, frames=frames, **kw)

    def ltx_video(self, *, prompt: str, frames: int = 49, **kw) -> "WF":
        from comfy_wb.builders.ltx_video import ltx_video

        return ltx_video(self, prompt=prompt, frames=frames, **kw)

    def flux_fill(self, *, mask: str, prompt: str, **kw) -> "WF":
        from comfy_wb.builders.flux_fill import flux_fill

        return flux_fill(self, mask=mask, prompt=prompt, **kw)

    def ic_light(self, *, prompt: str, **kw) -> "WF":
        from comfy_wb.builders.ic_light import ic_light

        return ic_light(self, prompt=prompt, **kw)

    def build(self) -> dict[str, Any]:
        """Validate the graph and return the dict ComfyUI expects."""
        validate(self._nodes)
        return {n.id: n.to_comfy() for n in self._nodes}

    def to_json(self, *, indent: int | None = 2) -> str:
        return json.dumps(self.build(), indent=indent)

    def dump(self) -> str:
        return dump(self._nodes)
