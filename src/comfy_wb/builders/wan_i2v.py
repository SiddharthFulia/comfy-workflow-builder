from __future__ import annotations


# Override via kwargs if your models/ folder differs.
WAN_I2V_CKPT = "wan_i2v_14B.safetensors"
WAN_I2V_CLIP = "clip_l.safetensors"
WAN_I2V_VAE = "wan_vae.safetensors"


def wan_i2v(
    wf,
    *,
    prompt: str,
    motion: float = 0.5,
    frames: int = 49,
    width: int = 832,
    height: int = 480,
    seed: int = 42,
    steps: int = 20,
    cfg: float = 6.5,
    negative: str = "",
    ckpt: str = WAN_I2V_CKPT,
    clip_name: str = WAN_I2V_CLIP,
    vae_name: str = WAN_I2V_VAE,
):
    """Append a Wan 2.1 14B I2V sub-graph. Requires preceding `LoadImage`."""
    if wf._last is None or wf._last.class_type != "LoadImage":
        raise ValueError("wan_i2v expects a LoadImage immediately before it")

    image = wf._last.link(0)

    ckpt_node = wf._add("CheckpointLoaderSimple", {"ckpt_name": ckpt})
    clip_node = wf._add("CLIPLoader", {"clip_name": clip_name, "type": "wan"})
    vae_node = wf._add("VAELoader", {"vae_name": vae_name})

    pos = wf._add("CLIPTextEncode", {"text": prompt, "clip": clip_node.link(0)})
    neg = wf._add("CLIPTextEncode", {"text": negative, "clip": clip_node.link(0)})

    latent = wf._add(
        "WanImageToVideo",
        {
            "image": image,
            "width": width,
            "height": height,
            "length": frames,
            "motion_bucket_id": motion,
            "vae": vae_node.link(0),
        },
    )

    sampler = wf._add(
        "KSampler",
        {
            "model": ckpt_node.link(0),
            "positive": pos.link(0),
            "negative": neg.link(0),
            "latent_image": latent.link(0),
            "seed": seed,
            "steps": steps,
            "cfg": cfg,
            "sampler_name": "euler",
            "scheduler": "normal",
            "denoise": 1.0,
        },
    )

    wf._add("VAEDecode", {"samples": sampler.link(0), "vae": vae_node.link(0)})
    return wf
