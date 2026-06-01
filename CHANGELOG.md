# Changelog

All notable changes to this project will be documented in this file.
Format follows [Keep a Changelog](https://keepachangelog.com/).

## [0.1.0] - 2026-06-01

### Added
- Initial release.
- `WF` fluent builder (`load_image`, `save_image`, `save_video`, `clip_text`, `ksampler`, `vae_decode`, `vae_encode`).
- Builders: `wan_i2v`, `wan_22`, `hunyuan`, `ltx_video`, `flux_fill`, `ic_light`.
- Monotonic ID allocator, cycle detector, missing-input checker.
- Text tree graph dumper.
- `comfy-wb` CLI: `build`, `dump`, `check`.
- Pydantic-typed node specs.
- Models-presence checker against a ComfyUI `models/` directory.
- pytest suite covering ids, validation, dump, builder topology, models check.
