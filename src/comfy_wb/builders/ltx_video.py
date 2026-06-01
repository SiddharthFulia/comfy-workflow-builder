from __future__ import annotations


LTX_CKPT = "ltx-video-2b.safetensors"
LTX_T5 = "t5xxl_fp16.safetensors"
LTX_VAE = "ltx_vae.safetensors"


def ltx_video(
    wf,
    *,
    prompt: str,
    frames: int = 49,
    width: int = 768,
    height: int = 512,
    seed: int = 42,
    steps: int = 25,
    cfg: float = 3.0,
    negative: str = "low quality, blurry",
    ckpt: str = LTX_CKPT,
    t5_name: str = LTX_T5,
    vae_name: str = LTX_VAE,
):
    """Append an LTX-Video sub-graph."""
    if wf._last is None or wf._last.class_type != "LoadImage":
        raise ValueError("ltx_video expects a LoadImage immediately before it")

    image = wf._last.link(0)

    ckpt_node = wf._add("CheckpointLoaderSimple", {"ckpt_name": ckpt})
    t5_node = wf._add("CLIPLoader", {"clip_name": t5_name, "type": "ltxv"})
    vae_node = wf._add("VAELoader", {"vae_name": vae_name})

    pos = wf._add("CLIPTextEncode", {"text": prompt, "clip": t5_node.link(0)})
    neg = wf._add("CLIPTextEncode", {"text": negative, "clip": t5_node.link(0)})

    latent = wf._add(
        "LTXVImageToVideo",
        {
            "image": image,
            "width": width,
            "height": height,
            "length": frames,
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
            "scheduler": "simple",
            "denoise": 1.0,
        },
    )

    wf._add("VAEDecode", {"samples": sampler.link(0), "vae": vae_node.link(0)})
    return wf
