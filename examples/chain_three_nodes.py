from comfy_wb import WF


def main() -> None:
    wf = WF()
    ckpt = wf._add("CheckpointLoaderSimple", {"ckpt_name": "v1-5-pruned-emaonly.safetensors"})
    pos = wf._add("CLIPTextEncode", {"text": "a cat", "clip": ckpt.link(1)})
    neg = wf._add("CLIPTextEncode", {"text": "lowres", "clip": ckpt.link(1)})
    latent = wf._add("EmptyLatentImage", {"width": 512, "height": 512, "batch_size": 1})
    sampler = wf.ksampler(
        model=ckpt.link(0),
        positive=pos.link(0),
        negative=neg.link(0),
        latent_image=latent.link(0),
    )
    decoded = wf.vae_decode(samples=sampler.link(0), vae=ckpt.link(2))
    wf.save_image("smoke")

    print(wf.to_json())
    print("\n--- dump ---")
    print(wf.dump())
    _ = decoded


if __name__ == "__main__":
    main()
