from __future__ import annotations


# 5B variant — lighter than 14B, fits consumer GPUs.
WAN_22_CKPT = "wan22_5B.safetensors"
WAN_22_CLIP = "clip_l.safetensors"
WAN_22_VAE = "wan22_vae.safetensors"


def wan_22(
    wf,
    *,
    prompt: str,
    motion: float = 0.5,
    frames: int = 49,
    width: int = 768,
    height: int = 432,
    seed: int = 42,
    steps: int = 18,
    cfg: float = 5.5,
    negative: str = "",
    ckpt: str = WAN_22_CKPT,
    clip_name: str = WAN_22_CLIP,
    vae_name: str = WAN_22_VAE,
):
    """Append a Wan 2.2 5B sub-graph."""
    if wf._last is None or wf._last.class_type != "LoadImage":
        raise ValueError("wan_22 expects a LoadImage immediately before it")

    image = wf._last.link(0)

    ckpt_node = wf._add("CheckpointLoaderSimple", {"ckpt_name": ckpt})
    clip_node = wf._add("CLIPLoader", {"clip_name": clip_name, "type": "wan22"})
    vae_node = wf._add("VAELoader", {"vae_name": vae_name})

    pos = wf._add("CLIPTextEncode", {"text": prompt, "clip": clip_node.link(0)})
    neg = wf._add("CLIPTextEncode", {"text": negative, "clip": clip_node.link(0)})

    latent = wf._add(
        "Wan22ImageToVideo",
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
