# Models

Every builder ships with a default filename. Override it via the builder
kwargs if your local copy is named differently:

```python
wf.wan_i2v(prompt="...", ckpt="my_wan_finetune.safetensors")
```

## Filenames

### Wan 2.1 I2V (14B) — `wan_i2v(...)`
| Slot       | Default filename               | Folder            |
|------------|--------------------------------|-------------------|
| checkpoint | `wan_i2v_14B.safetensors`      | `checkpoints/`    |
| clip       | `clip_l.safetensors`           | `clip/`           |
| vae        | `wan_vae.safetensors`          | `vae/`            |

### Wan 2.2 5B — `wan_22(...)`
| Slot       | Default filename             | Folder            |
|------------|------------------------------|-------------------|
| checkpoint | `wan22_5B.safetensors`       | `checkpoints/`    |
| clip       | `clip_l.safetensors`         | `clip/`           |
| vae        | `wan22_vae.safetensors`      | `vae/`            |

### Hunyuan Video — `hunyuan(...)`
| Slot       | Default filename                   | Folder            |
|------------|------------------------------------|-------------------|
| checkpoint | `hunyuan_video.safetensors`        | `checkpoints/`    |
| llm        | `llava_llama3_fp8.safetensors`     | `LLM/`            |
| clip       | `clip_l.safetensors`               | `clip/`           |
| vae        | `hunyuan_video_vae.safetensors`    | `vae/`            |

### LTX-Video — `ltx_video(...)`
| Slot       | Default filename               | Folder            |
|------------|--------------------------------|-------------------|
| checkpoint | `ltx-video-2b.safetensors`     | `checkpoints/`    |
| t5         | `t5xxl_fp16.safetensors`       | `clip/`           |
| vae        | `ltx_vae.safetensors`          | `vae/`            |

### Flux Fill — `flux_fill(...)`
| Slot       | Default filename             | Folder            |
|------------|------------------------------|-------------------|
| checkpoint | `flux1-fill.safetensors`     | `checkpoints/`    |
| clip-L     | `clip_l.safetensors`         | `clip/`           |
| T5         | `t5xxl_fp16.safetensors`     | `clip/`           |
| vae        | `ae.safetensors`             | `vae/`            |

### IC-Light — `ic_light(...)`
| Slot       | Default filename                              | Folder            |
|------------|-----------------------------------------------|-------------------|
| base ckpt  | `v1-5-pruned-emaonly.safetensors`             | `checkpoints/`    |
| iclight    | `iclight_sd15_fc.safetensors`                 | `iclight/`        |
| vae        | `vae-ft-mse-840000-ema-pruned.safetensors`    | `vae/`            |

## Verifying

```bash
comfy-wb check workflow.json --models-dir ~/ComfyUI/models
```

This walks the directory tree and confirms every filename referenced by a
node input is present somewhere under `models/`. It does not check hashes.
