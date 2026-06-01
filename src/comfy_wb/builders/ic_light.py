from __future__ import annotations


IC_LIGHT_MODEL = "iclight_sd15_fc.safetensors"
IC_LIGHT_BASE = "v1-5-pruned-emaonly.safetensors"
IC_LIGHT_VAE = "vae-ft-mse-840000-ema-pruned.safetensors"


def ic_light(
    wf,
    *,
    prompt: str,
    negative: str = "lowres, bad anatomy",
    seed: int = 42,
    steps: int = 25,
    cfg: float = 2.0,
    base_ckpt: str = IC_LIGHT_BASE,
    iclight_model: str = IC_LIGHT_MODEL,
    vae_name: str = IC_LIGHT_VAE,
):
    """Append an IC-Light relighting sub-graph. Previous node must be `LoadImage`."""
    if wf._last is None or wf._last.class_type != "LoadImage":
        raise ValueError("ic_light expects a LoadImage immediately before it")

    subject = wf._last.link(0)

    base = wf._add("CheckpointLoaderSimple", {"ckpt_name": base_ckpt})
    iclight = wf._add(
        "ICLightApply",
        {"model": base.link(0), "iclight_model": iclight_model},
    )
    vae_node = wf._add("VAELoader", {"vae_name": vae_name})

    pos = wf._add("CLIPTextEncode", {"text": prompt, "clip": base.link(1)})
    neg = wf._add("CLIPTextEncode", {"text": negative, "clip": base.link(1)})

    encoded = wf._add("VAEEncode", {"pixels": subject, "vae": vae_node.link(0)})

    sampler = wf._add(
        "KSampler",
        {
            "model": iclight.link(0),
            "positive": pos.link(0),
            "negative": neg.link(0),
            "latent_image": encoded.link(0),
            "seed": seed,
            "steps": steps,
            "cfg": cfg,
            "sampler_name": "dpmpp_2m",
            "scheduler": "karras",
            "denoise": 0.95,
        },
    )

    wf._add("VAEDecode", {"samples": sampler.link(0), "vae": vae_node.link(0)})
    return wf
