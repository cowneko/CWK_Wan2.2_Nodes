# Changelog

All notable changes to CWK_Wan2.2_Nodes are documented here.  
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## [1.0.0] — 2025-06-09

Initial public release.

### Added

**CWK Wan2.2 Prompt Composer** (`cwk_wan22_prompt_composer.js` + `nodes.py`)
- Multi-block prompt timeline with fully custom LiteGraph/canvas UI — no native ComfyUI widget mixing
- Per-block fields: prompt text, duration (seconds), seed, two independent LoRA stacks (high-noise / low-noise), enable/disable toggle
- Live stats bar between toolbar button groups showing enabled block count and total duration
- Bulk toolbar: Enable All, Disable All, Randomise All Seeds, Save Preset, Load & Manage Presets
- File-based preset system using the ComfyUI `/api/userdata/` endpoint — presets saved as `<collection>.json` in `ComfyUI/user/default/`
- Load & Manage Presets panel: inline preset rename (double-click or ✎ button), delete (✕), folder selector that reloads the list on change
- Outputs `WAN22_PIPELINE` custom type for downstream nodes

**CWK Wan2.2 Pipeline Splitter** (`nodes.py`)
- Extracts prompt, frame count, LoRA stacks, and seed for a single clip by index
- Designed for static (non-looping) multi-clip graphs

**CWK Wan2.2 LoRA Applier** (`nodes.py`)
- Applies a `LORA_STACK` to a model/clip pair via ComfyUI's standard `LoraLoader`
- Loop-safe: uses proper ComfyUI loader rather than manual tensor cloning

**CWK Wan2.2 Loop Open** (`nodes.py`)
- Loop entry point with class-level session state persisted across ComfyUI re-queues
- Advances clip index automatically on each re-queue
- Detects and resets stale sessions on pipeline change or `force_reset` trigger
- Emits per-clip: image, latent, prompt, frame count, LoRA stacks, seed, loop state

**CWK Wan2.2 Loop Close** (`nodes.py`)
- Frame accumulator with configurable overlap blending: `blend_linear`, `blend_sqrt`, `replace`
- Overlap side: `start` (continuation) or `end` (loop)
- `final_only` mode: suppresses video-combine node output until all clips are done
- Sends `cwk_wan22_loop_continue` sync event to trigger automatic re-queue
- Clears session on loop completion

**CWK Wan2.2 Image Prep** (`web_cwk_wan_image_prep.js` + `nodes.py`)
- Pure JavaScript/canvas UI drawn directly on the node — no DOM overlays, no native widget mixing
- Browser image upload via `fetch('/upload/image')`, filename stored as a serialised widget
- Interactive drag-and-resize crop frame locked to the output aspect ratio
- Resolution presets: 16:9 (832×480 and 1280×720), 9:16 (480×832 and 720×1280), 1:1 (1024×1024)
- Parameter outputs wired directly to downstream KSampler nodes: `width`, `height`, `frame_rate`, `scheduler`, `sampler_name`, `total_steps`, `split_steps`, `cfg_scale`
- Image priority: JS-uploaded file → connected IMAGE input → black placeholder

### Fixed

- `WEB_DIRECTORY` registration in `__init__.py` — JS-driven nodes were silently reverting to plain defaults without it
- `common_upscale` tensor dimension error resolved via BHWC↔BCHW permutation
- Crop overlay rendering: surrounding strips painted instead of `clearRect` to avoid transparent/gray artefact
- Black output images: upload routed through `fetch('/upload/image')` so ComfyUI serialises the filename correctly
- Large empty UI gap below Image Prep node: preview repositioned beside output pins
- Preset load panel not refreshing after second save: `buildList()` now called after panel is appended to DOM
- Preset file not created: ComfyUI `/api/userdata/{file}` route only accepts a single path segment — removed subdirectory path and query params that caused silent 404s

---

*Versions prior to 1.0.0 were internal development iterations.*
