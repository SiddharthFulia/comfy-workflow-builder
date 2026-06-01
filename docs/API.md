# API Reference

Every method on `WF` is chainable and returns `self`, except where noted.

## Construction

### `WF()`
Create a new empty workflow.

### `wf.build() -> dict`
Validate the graph and return the dict ComfyUI accepts at `POST /prompt`.

### `wf.to_json(indent=2) -> str`
Convenience: `json.dumps(wf.build(), indent=indent)`.

### `wf.dump() -> str`
Return a text tree of the graph (does not validate).

### `wf.nodes` / `wf.last` / `wf.by_class(class_type)`
Inspect the current node list.

## Atomic node helpers

### `load_image(image: str)`
Append a `LoadImage` node (outputs: image @ slot 0, mask @ slot 1).

### `save_image(filename_prefix='ComfyUI')`
Append a `SaveImage` node wired to the previous node's slot 0.

### `save_video(filename: str, fps: int = 24)`
Append a `VHS_VideoCombine` node wired to the previous node's slot 0.

### `clip_text(text: str, clip_link: list) -> Node`
Append a `CLIPTextEncode` node. Returns the node so you can re-use it.

### `ksampler(*, model, positive, negative, latent_image, seed=42, steps=20, cfg=6.5, sampler_name='euler', scheduler='normal', denoise=1.0) -> Node`
Append a `KSampler` node.

### `vae_decode(samples, vae) -> Node`
Append a `VAEDecode` node.

### `vae_encode(pixels, vae) -> Node`
Append a `VAEEncode` node.

## Builders

Each builder expects a `LoadImage` to be the most recent node.

### `wan_i2v(*, prompt, motion=0.5, frames=49, width=832, height=480, seed=42, steps=20, cfg=6.5, negative='')`
Wan 2.1 14B image-to-video. Models: `wan_i2v_14B.safetensors`, `clip_l.safetensors`, `wan_vae.safetensors`.

### `wan_22(*, prompt, motion=0.5, frames=49, width=768, height=432, seed=42, steps=18, cfg=5.5, negative='')`
Wan 2.2 5B image-to-video. Models: `wan22_5B.safetensors`, `clip_l.safetensors`, `wan22_vae.safetensors`.

### `hunyuan(*, prompt, frames=49, width=720, height=480, seed=42, steps=30, cfg=7.0, negative='')`
Hunyuan Video. Models: `hunyuan_video.safetensors`, `llava_llama3_fp8.safetensors`, `hunyuan_video_vae.safetensors`, `clip_l.safetensors`.

### `ltx_video(*, prompt, frames=49, width=768, height=512, seed=42, steps=25, cfg=3.0, negative='low quality, blurry')`
LTX-Video. Models: `ltx-video-2b.safetensors`, `t5xxl_fp16.safetensors`, `ltx_vae.safetensors`.

### `flux_fill(*, mask, prompt, negative='', seed=42, steps=20, cfg=3.5)`
Flux Fill (inpaint/outpaint). Models: `flux1-fill.safetensors`, `clip_l.safetensors`, `t5xxl_fp16.safetensors`, `ae.safetensors`.

### `ic_light(*, prompt, negative='lowres, bad anatomy', seed=42, steps=25, cfg=2.0)`
IC-Light relighting. Models: `iclight_sd15_fc.safetensors`, `v1-5-pruned-emaonly.safetensors`, `vae-ft-mse-840000-ema-pruned.safetensors`.

## Validation

### `comfy_wb.validate(nodes) -> None`
Raise `GraphError` on duplicate ids, missing inputs, or cycles.

### `comfy_wb.dump(nodes) -> str`
Same as `wf.dump()` but takes a list of nodes.

## Model presence check

### `comfy_wb.models_check.check(graph, models_dir) -> list[(id, key, filename)]`
Return one tuple per missing model file.
