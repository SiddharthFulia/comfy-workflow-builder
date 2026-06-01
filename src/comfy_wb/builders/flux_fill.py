from __future__ import annotations


FLUX_FILL_CKPT = "flux1-fill.safetensors"
FLUX_CLIP_L = "clip_l.safetensors"
FLUX_T5 = "t5xxl_fp16.safetensors"
FLUX_VAE = "ae.safetensors"


def flux_fill(
    wf,
    *,
    mask: str,
    prompt: str,
    negative: str = "",
    seed: int = 42,
    steps: int = 20,
    cfg: float = 3.5,
    ckpt: str = FLUX_FILL_CKPT,
    clip_l: str = FLUX_CLIP_L,
    t5_name: str = FLUX_T5,
    vae_name: str = FLUX_VAE,
):
    """Append a Flux Fill sub-graph. Previous node must be `LoadImage` (the scene)."""
    if wf._last is None or wf._last.class_type != "LoadImage":
        raise ValueError("flux_fill expects a LoadImage immediately before it")

    image_node = wf._last
    image = image_node.link(0)

    mask_node = wf._add("LoadImage", {"image": mask})
    mask_link = mask_node.link(1)  # slot 1 = mask output of LoadImage

    ckpt_node = wf._add("CheckpointLoaderSimple", {"ckpt_name": ckpt})
    dual_clip = wf._add(
        "DualCLIPLoader",
        {"clip_name1": clip_l, "clip_name2": t5_name, "type": "flux"},
    )
    vae_node = wf._add("VAELoader", {"vae_name": vae_name})

    pos = wf._add("CLIPTextEncode", {"text": prompt, "clip": dual_clip.link(0)})
    neg = wf._add("CLIPTextEncode", {"text": negative, "clip": dual_clip.link(0)})

    inpaint = wf._add(
        "InpaintModelConditioning",
        {
            "positive": pos.link(0),
            "negative": neg.link(0),
            "vae": vae_node.link(0),
            "pixels": image,
            "mask": mask_link,
        },
    )

    sampler = wf._add(
        "KSampler",
        {
            "model": ckpt_node.link(0),
            "positive": inpaint.link(0),
            "negative": inpaint.link(1),
            "latent_image": inpaint.link(2),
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
