# comfy-workflow-builder

Programmatically build [ComfyUI](https://github.com/comfyanonymous/ComfyUI) workflow JSON graphs from
Python — without ever opening the node editor or hand-editing JSON.

```python
from comfy_wb import WF

wf = (
    WF()
    .load_image("hero.jpg")
    .wan_i2v(prompt="a cinematic dolly-in, golden hour", motion=0.6, frames=49)
    .save_video("out.mp4")
    .build()
)
# wf is a dict ready to POST to /prompt on ComfyUI
```

## Why

The ComfyUI workflow JSON is brittle: node IDs are stringified ints, every input is either a
literal or a `[upstream_id, slot_index]` tuple, and one typo silently breaks the entire graph.
This library gives you a tiny **fluent API** + typed **builders** for the popular AI-video and
image stacks, so you can compose pipelines in code, run them through CI, and ship reproducible
workflows.

## Install

```bash
pip install comfy-workflow-builder
# or, from source:
pip install -e ".[dev]"
```

## Fluent API tour

```python
from comfy_wb import WF

# 1. Wan 2.1 image-to-video (14B)
WF().load_image("frame.png").wan_i2v(prompt="slow push-in", motion=0.55).save_video("a.mp4").build()

# 2. Wan 2.2 5B (lighter, faster)
WF().load_image("frame.png").wan_22(prompt="parallax pan").save_video("b.mp4").build()

# 3. Hunyuan Video
WF().load_image("frame.png").hunyuan(prompt="floating particles").save_video("c.mp4").build()

# 4. LTX-Video
WF().load_image("frame.png").ltx_video(prompt="quick zoom-out").save_video("d.mp4").build()

# 5. Flux Fill (inpaint / outpaint with a mask)
WF().load_image("scene.png").flux_fill(mask="mask.png", prompt="add a sofa").save_image("e.png").build()

# 6. IC-Light (relight any subject)
WF().load_image("portrait.png").ic_light(prompt="warm rim light from the left").save_image("f.png").build()
```

Every builder method is type-checked via pydantic, auto-allocates node IDs, and returns the
running `WF` so you can chain again.

## Built-in builders

| Builder            | Method                | Models expected                             |
|--------------------|-----------------------|---------------------------------------------|
| Wan 2.1 I2V (14B)  | `.wan_i2v(...)`       | `wan_i2v_14B.safetensors` + clip + vae      |
| Wan 2.2 5B         | `.wan_22(...)`        | `wan22_5B.safetensors` + clip + vae         |
| Hunyuan Video      | `.hunyuan(...)`       | `hunyuan_video.safetensors` + llm + vae     |
| LTX-Video          | `.ltx_video(...)`     | `ltx-video-2b.safetensors` + t5 + vae       |
| Flux Fill          | `.flux_fill(...)`     | `flux1-fill.safetensors` + clip + vae       |
| IC-Light           | `.ic_light(...)`      | `iclight_sd15_fc.safetensors` + sd15        |

See [`docs/MODELS.md`](docs/MODELS.md) for the exact filenames each builder looks for.

## CLI

```bash
# Emit a Wan I2V workflow as JSON
comfy-wb build wan-i2v --image hero.jpg --prompt "cinematic pan" --out workflow.json

# Print the graph tree
comfy-wb dump workflow.json

# Validate that all referenced models exist under a ComfyUI models dir
comfy-wb check workflow.json --models-dir ~/ComfyUI/models
```

## Graph dump

```text
WF (7 nodes)
  [1] LoadImage(image='hero.jpg')
  [2] CLIPTextEncode(text='cinematic pan')      <- [3, 0]
  [3] CLIPLoader(name='clip_l.safetensors')
  [4] CheckpointLoaderSimple(ckpt='wan_i2v_14B.safetensors')
  [5] KSampler(steps=20, cfg=6.5, seed=42)      <- [4,0] [2,0] [1,0]
  [6] VAEDecode                                  <- [5, 0] [4, 2]
  [7] SaveVideo(filename='out.mp4')             <- [6, 0]
```

## License

MIT (c) 2026 Siddharth Fulia
