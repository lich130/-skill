---
name: zbrush-head-turnaround
description: >-
  End-to-end workflow for generating pixel-aligned multi-view 3D character head
  turnaround sheets (5-angle 0/45/90/135/180 or 8-angle), ZBrush high-poly
  renders (Colored/Gray-Clay x With-Hair/Hairless-Eyebrowless-Eyelashless),
  skin-tone-preserving unlit Albedo estimates, 8K full-canvas (8192x2560, 16:5 = 3.2:1)
  edge-shock & micro-pore precision mastering, and splitting EVERY sheet into 5
  individual single-angle view images. Use whenever the user asks to generate
  multi-view head references, ZBrush high-poly sculpt renders, character face
  Albedo sheets, or multi-angle 3D head modeling turnarounds. 深肤色去光照、无毛发写实与固有色五视图。
---

# ZBrush Multi-View Head Turnaround, Albedo & Single-Angle Splitter Skill

## Skin color and surface quality · v1.2

For any request involving hairless skin, deep complexions or Albedo, read [skin reference and QA](./references/skin_albedo_v1.0.md) before generating anything. This section takes priority over generic mastering instructions.

- If the user only wants 03 and 05, produce just those two and their ten views. Preserve the input layout. Select `--layout tripo` for front, left-facing 45°, left-facing 90°, right-facing 90° and back, or keep the classic order below.
- Check the entire scalp, temples, cheeks, jaw, neck and back for repeated gouges or crescent patterns. If inherited, regenerate 03 from clean same-era photos with a smooth surface and no embossed detail. Discard the flawed texture reference. For an AI-only job regenerate failed results with the image model. Never apply a cleanup filter or use the local synthesis fallback for an AI-only request.
- If even the new render contains pattern artifacts, generate a smooth color anchor with the 05 prompt, then use that clean anchor plus the original photo to render 03 with soft diffuse light. Recheck identity and alignment. Avoid extra relief on all passes with `--natural-skin`.
- Compare diffuse cheek patches with highlights and shadow zones separately. No fixed target shade, blanket brightening or color correction by ethnicity. Describe 05 as a multi-view estimate and disclose unverified UV registration and residual shading. Record the actual generator and native resolution.

Follow this 5-phase production pipeline whenever generating multi-view 3D character/celebrity/athlete head turnarounds, ZBrush high-poly renders, and unlit Albedo sheets.

## Global Environment & Storage Constraints

1. **Zero `C:` Drive Bloat (Mandatory)**:
   - Never store preview images, reference crops, or output PNGs on `C:` drive. Write all working `_ref` folders, scripts, and deliverables onto the user's project data drive (default `I:\BALL\<角色名>\...`).
   - Keep raw images for review. Limit cleanup to disposable files created by this run. Never clear a shared cache.
2. **Windows PowerShell 5.1 Syntax**:
   - Never chain shell commands with `&&` or `||`. Write multi-line Python utilities to a temporary `.py` file on `I:` drive (or invoke [master_and_split_turnaround.py](./scripts/master_and_split_turnaround.py) directly).
3. **Anti-Bot & Concurrency Discipline**:
   - Never click, wait out, or bypass CAPTCHA / Cloudflare verification challenges (e.g., `gettyimages`). Use Bing Images fullscreen preview viewer (`www.bing.com/images` via `browser` subagent with `Model: "flash"`), Wikimedia Commons API, and user-provided video frames.
   - Keep `image-generator` concurrency to **1 sequential call at a time** (max 2 only when capacity is healthy), and for services with small upload limits, pass a single lightweight `<250 KB` JPEG input** (or composite reference board) into `generate_image` from `I:` drive (passing `10+ MB` 8K PNGs or multiple heavy files triggers HTTP 503 errors).

---

## Phase 1: Age-Pure Multi-Angle Reference Collection

1. Search and collect **6–8 sharp, watermark-free close-up portraits** strictly from the **exact target age/era** covering `0° 正面`, `45° 斜侧`, and `90° 正侧面` (neutral closed-mouth expression, unobstructed forehead/jawline where possible).
2. **Strict Age-Isolation Rule**:
   - `generate_image` accepts at most 3 `ImagePaths`. **Never pass a photo from an older/different age just to transfer a hairstyle**—doing so contaminates eye bags, nasolabial folds, and jaw width.
   - Crop out all year captions, microphones, jersey text, and browser UI. Build one clean `2x3` age-pure multi-angle collage (`master_6ref.png`) plus 2 sharpest front/3-quarter crops, and specify any hairstyle modification purely in prompt text.

---

## Phase 2: Master Anchor Sheet 1 (`01_有颜色_有毛发`) & Visual QA

1. Invoke `image-generator` (`AspectRatio: "21:9"` preferred ultra-wide native canvas so 5 side-by-side heads get maximum native pixel density with minimal top/bottom waste; fall back to `"16:9"` only if `"21:9"` is unavailable) using the prompt template in [prompt_templates.md](./references/prompt_templates.md) to generate **Sheet 1 (`有颜色 + 有毛发`)** first:
   - **Massive Head Occupancy (`头像占比要大`)**: Bare head + clean mid-neck 3D geometric sculpt slice (**NO shoulders, NO chest block, NO shirt/collar**—shoulders cut head pixel size in half).
   - **5 Orthographic Angles in One Horizontal Row**: `0° 正面 | 45° 斜侧45° | 90° 正侧面 | 135° 侧后45° | 180° 正背面`, tightly spaced side-by-side on uniform `#26282C` dark ZBrush viewport charcoal-gray background, sharing exact horizontal crown, brow, eye, ear, nose, chin, and neck-cut alignment lines.
2. **Mandatory Visual Verification (`read_file`)**:
   - Inspect Sheet 1 against the authentic era photos before deriving Sheets 2–5.
   - Verify exact target age (under-eye tightness, cheek fullness, jaw contour, era-accurate facial hair), natural continuous eyebrows (heal any accidental shaved brow slit via collinear pixel interpolation or edit pass), and 5-view scale alignment.

---

## Phase 3: Sequential Pixel-Locked Derivation of Sheets 2, 3, 4 & 5

Derive the remaining 4 passes sequentially from the verified raw Master Sheet 1 (first copy/compress intermediate Sheet 1, Sheet 2, and Sheet 3 outputs onto `I:\BALL\<角色名>\_ref\*.jpg` at `<250 KB` quality=89 using the exact same `AspectRatio` `"21:9"` as Sheet 1 so downstream sandboxed `image-generator` subagents can read them directly from `I:` without cross-brain path errors or 503 payload timeouts; see [prompt_templates.md](./references/prompt_templates.md) for exact prompts):

1. **Sheet 2 (`02_无颜色_有毛发`)**: Input = `[Sheet 1]`. Convert 100% pixel-aligned into monochrome neutral ZBrush `MatCap Gray` / KeyShot `#8E9196` matte digital sculpting clay (including monochrome clay eyeballs), keeping all sculpted hair, eyebrows, and facial hair relief.
2. **Sheet 3 (`03_有颜色_无毛发`)**: Input = `[Sheet 1]`. Keep 100% pixel-aligned colored ZBrush skin polypaint while **removing ALL hair—explicitly removing scalp hair, hairline shadow, facial hair, ALL EYEBROWS, AND ALL UPPER/LOWER EYELASHES (`包括眉毛、上下睫毛及睫毛根部眼线阴影全部彻底去除`)**, leaving a seamless bald, eyebrow-less, eyelash-less, clean-shaven bare anatomical head with clean naked upper/lower eyelid rims (`干净裸露的上下睑缘结构`) matching forehead/eyelid skin tone.
3. **Sheet 4 (`04_无颜色_无毛发`)**: Inputs = `[Sheet 3, Sheet 2]`. Pure monochrome ZBrush gray clay bare-head sculpt (`face_high` pure anatomical skull/face + smooth gray clay eyeball subtools, zero scalp hair, zero eyebrows, **zero upper/lower eyelashes**, clean sculpted naked tarsal eyelid margins, zero hairline boundary).
4. **Sheet 5 (05 · skin Albedo estimate)**: Use clean 03 as geometry anchor. Remove specular contamination and illumination in separate steps. Protect natural pigmentation, the lip boundary and eyelid volumes. Verify the [skin checklist](./references/skin_albedo_v1.0.md). If generation fails, retry with clean sources. Only use `--synthesize-albedo` for an explicitly accepted approximate preview with appropriate masks.

---

## Phase 4: 8K Full-Canvas (`8192x2560`, `16:5 = 3.2:1`) Precision Mastering

Run [master_and_split_turnaround.py](./scripts/master_and_split_turnaround.py) on the raw `21:9` (or `16:9`) sheets to produce the aligned **`8192x2560` (`16:5 = 3.2:1` optimal 5-head full-canvas ratio; 4K equivalent `4096x1280`, or `8192x2730` `3:1` for very tall hairstyles)** master sheets with zero wasted top/bottom gray space:

- Detects the union foreground bounding box across all passes and crops/pads isotropically (`exact 3.2000:1`, **zero aspect distortion, zero hair/neck clipping**) so the 5 heads fill both horizontal (`~97%`) and vertical (`~93%`) canvas bounds cleanly.
- On passes 01, 02 and 04 only, unless disabled, applies **Anti-Aliased Circular Shock-Filter Deconvolution** (compressing blurry `6x` upscaled ear-cartilage, eyelid, nostril, and lip ramps into crisp `2.5 px` 3D sculptural creases without haloing or diagonal rim staircasing).
- Applies a **Shared-Seed `8192x4096` ZBrush Cellular Micro-Pore & Hair-Follicle 3D Relief Field** on passes 01, 02 and 04 unless disabled with `--natural-skin` so every `2–4 px` 8K pore aligns pixel-for-pixel between Colored and Gray Clay renders while keeping the `#26282C` background 100% noise-free.

---

## Phase 5 (Mandatory Final Step): Split EVERY Sheet into 5 Individual Single-Angle Images

**Always execute this final step on EVERY generated turnaround sheet (`每张图都裁切为单独的 5 个视角图片`)**—built directly into [master_and_split_turnaround.py](./scripts/master_and_split_turnaround.py):

1. **Per-Sheet 5-Angle Cropping (`0deg / 45deg / 90deg / 135deg / 180deg`)**:
   - Automatically locates the 4 minimum-foreground valley columns between the 5 heads across the union of all sheets.
   - Computes **ONE unified single-view canvas dimension `(W_view, H_view)`** and **shared vertical bounds `[Y_top, Y_bot]`** across all 5 angles and all 5 sheets:
     - Every single-angle image across all 5 views (`01_0deg_正面`, `02_45deg_斜侧45度`, `03_90deg_正侧面`, `04_135deg_侧后45度`, `05_180deg_正背面`) shares the **exact same pixel width & height** and **exact horizontal eye/ear/nose/chin Y-row alignment** for direct import into ZBrush `Draw -> Front-Back / Left-Right` grids or Maya/Blender image planes.
     - For each angle, all 5 material sheets (`有色有毛发`, `无色有毛发`, `有色无毛发`, `无色无毛发`, `无阴影纯色Albedo`) share the **exact same pixel crop & centering coordinates** (check landmark alignment separately) with adjacent heads masked cleanly to uniform `#26282C` background.
   - Outputs all `5 sheets x 5 views = 25` individual single-angle PNGs into `<output_dir>\单视角裁切_每张5视角\<sheet_subfolder>\`.
2. **Command Invocation & Verification**:
   ```powershell
   python "C:\Users\zhukaixuan\.gemini\config\skills\zbrush-head-turnaround\scripts\master_and_split_turnaround.py" `
     --output-dir "I:\BALL\<角色名>\8192x2560_高模与Albedo五张" `
     --prefix "<角色名>" `
     --width 8192 --height 2560 `
     --s1 "<path_to_sheet1_colored_hair>" `
     --s2 "<path_to_sheet2_clay_hair>" `
     --s3 "<path_to_sheet3_colored_bare>" `
     --s4 "<path_to_sheet4_clay_bare>" `
     --s5 "<path_to_sheet5_albedo>" --natural-skin
   ```
3. **Final Verification Checklist**:
   - Confirm all 5 combined `8192x2560` PNGs AND all `25` split single-angle PNGs (`5` per sheet) exist on `I:` drive with identical per-view dimensions.
   - Confirm `read_file` visual spot-check on 1 combined sheet and 1 split single-angle view.
   - Preserve input photos and generated originals. Present clickable `[filename](file:///I:/...)` links to the user.
