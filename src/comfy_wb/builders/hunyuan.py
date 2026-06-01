from __future__ import annotations


HUNYUAN_CKPT = "hunyuan_video.safetensors"
HUNYUAN_LLM = "llava_llama3_fp8.safetensors"
HUNYUAN_VAE = "hunyuan_video_vae.safetensors"
HUNYUAN_CLIP = "clip_l.safetensors"


def hunyuan(
    wf,
    *,
    prompt: str,
    frames: int = 49,
    width: int = 720,
    height: int = 480,
    seed: int = 42,
    steps: int = 30,
    cfg: float = 7.0,
    negative: str = "",
    ckpt: str = HUNYUAN_CKPT,
    llm_name: str = HUNYUAN_LLM,
    vae_name: str = HUNYUAN_VAE,
    clip_name: str = HUNYUAN_CLIP,
):
    """Append a Hunyuan Video sub-graph wired to a preceding LoadImage."""
    if wf._last is None or wf._last.class_type != "LoadImage":
        raise ValueError("hunyuan expects a LoadImage immediately before it")

    image = wf._last.link(0)

    ckpt_node = wf._add("HunyuanVideoLoader", {"ckpt_name": ckpt})
    llm_node = wf._add("LLMLoader", {"llm_name": llm_name})
    clip_node = wf._add("CLIPLoader", {"clip_name": clip_name, "type": "hunyuan"})
    vae_node = wf._add("VAELoader", {"vae_name": vae_name})

    pos = wf._add(
        "HunyuanTextEncode",
        {"text": prompt, "clip": clip_node.link(0), "llm": llm_node.link(0)},
    )
    neg = wf._add(
        "HunyuanTextEncode",
        {"text": negative, "clip": clip_node.link(0), "llm": llm_node.link(0)},
    )

    latent = wf._add(
        "HunyuanImageToVideo",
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
            "sampler_name": "dpmpp_2m",
            "scheduler": "karras",
            "denoise": 1.0,
        },
    )

    wf._add("VAEDecode", {"samples": sampler.link(0), "vae": vae_node.link(0)})
    return wf
