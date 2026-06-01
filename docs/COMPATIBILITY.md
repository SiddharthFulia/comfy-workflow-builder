# Compatibility

`comfy-workflow-builder` emits raw ComfyUI workflow JSON that you `POST` to
`/prompt`. The library has no runtime dependency on ComfyUI itself — it only
needs to know which custom-node class names and input keys to use.

## Tested with

| ComfyUI version | Status        | Notes                                                |
|-----------------|---------------|------------------------------------------------------|
| 0.3.10          | OK            | Latest as of writing.                                |
| 0.3.x           | OK            | Wan / Hunyuan / LTX / Flux Fill / IC-Light all run.  |
| 0.2.x           | mostly OK     | Some Wan 2.2 nodes may need updating.                |

## Custom-node packs assumed

| Builder      | Custom-node pack                                      |
|--------------|-------------------------------------------------------|
| wan_i2v      | `ComfyUI-WanVideoWrapper` (or core Wan support)       |
| wan_22       | `ComfyUI-WanVideoWrapper` (>= 1.4)                    |
| hunyuan      | `ComfyUI-HunyuanVideoWrapper`                         |
| ltx_video    | `ComfyUI-LTXVideo`                                    |
| flux_fill    | core ComfyUI (no extra pack needed)                   |
| ic_light     | `ComfyUI-IC-Light`                                    |
| save_video   | `ComfyUI-VideoHelperSuite` (VHS_VideoCombine)         |

If a pack renames a class or changes an input key, you can subclass the
builder and override the class names — every builder takes the model
filenames as keyword arguments, but class names live as constants you can
patch from your own code.

## Python

| Python | Status |
|--------|--------|
| 3.11   | tested |
| 3.12   | tested |
| 3.13   | should work (pydantic supports it) |
