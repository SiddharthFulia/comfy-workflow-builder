from __future__ import annotations

from typing import Callable

from comfy_wb.builders.flux_fill import flux_fill
from comfy_wb.builders.hunyuan import hunyuan
from comfy_wb.builders.ic_light import ic_light
from comfy_wb.builders.ltx_video import ltx_video
from comfy_wb.builders.wan_22 import wan_22
from comfy_wb.builders.wan_i2v import wan_i2v


BUILDERS: dict[str, Callable] = {
    "wan-i2v": wan_i2v,
    "wan-22": wan_22,
    "hunyuan": hunyuan,
    "ltx-video": ltx_video,
    "flux-fill": flux_fill,
    "ic-light": ic_light,
}


def get(name: str) -> Callable:
    """Look up a builder by hyphenated name."""
    if name not in BUILDERS:
        raise KeyError(f"unknown builder: {name!r}. Known: {sorted(BUILDERS)}")
    return BUILDERS[name]
