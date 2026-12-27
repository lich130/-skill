# Nano Banana 3 Prompt Templates for 5-Angle ZBrush Head Turnarounds

Use these battle-tested prompts with `image-generator` (`AspectRatio: "21:9"` preferred ultra-wide native canvas for 5 side-by-side heads so minimal top/bottom empty background is generated—fall back to `"16:9"` only if `"21:9"` is unavailable; sequential 1-call-at-a-time execution, passing a single `<250 KB` JPEG reference board/input).

---

## 1. Master Anchor Sheet 1 (`01_有颜色_有毛发`)

- **Inputs**: Single `<250 KB` age-pure, text-free, watermark-free 6-panel face reference board (`[master_6ref_collage.jpg]`).
- **Prompt Structure**:
  > Ultra-high-resolution 21:9 ultra-wide ZBrush / KeyShot / Marmoset Toolbag High-Poly 3D Character Head Sculpt HD Studio Render turnaround sheet showing **5 aligned orthographic turnaround angles** of **[CHARACTER NAME, EXACT AGE & ERA]**:
  > 1. **Exact Era Likeness & Anatomy**: Strictly match the [AGE]-year-old facial bone structure and soft tissue in the reference images ([describe brow ridge, eyelid fold/gaze, under-eye tightness, nasal bridge/tip/alae, cheekbone-to-jaw transition, chin shape, and closed neutral lip shape]). Neutral relaxed closed-mouth expression.
  > 2. **Hair, Eyebrows & Era-Accurate Facial Hair (`有毛发`)**: [Describe exact hairstyle leaving forehead/ears/jawline clean, natural continuous eyebrows without accidental shaved slits, and exact facial hair or 100% clean-shaven skin].
  > 3. **ZBrush High-Poly Bare-Neck Sculpt Style (Massive Head Occupancy)**: True 3D sculpted head + mid-neck mesh with realistic skin polypaint/subsurface shader, fine skin micro-pores, and crisp studio 3-point key/fill/rim lighting. **Slice cleanly at cylindrical mid-neck (narrower than ear-to-ear width—NO shoulders, NO chest pedestal, NO shirt/collar!)** on a solid uniform `#26282C` dark charcoal-gray ZBrush viewport background, zero text or grid lines.
  > 4. **5-Angle Horizontal Orthographic Row (Full-Canvas Tight Framing)**: From left to right in ONE tight horizontal row filling both the horizontal width and vertical height of the ultra-wide frame (~5% top/bottom margin so zero hair or neck is clipped and minimal top/bottom background is wasted): **0° Direct Front | 45° Front Three-Quarter | 90° True Side Profile | 135° Rear Three-Quarter | 180° Direct Back**, with strict horizontal alignment of crown, brow, eye, ear, nose, chin, and neck-cut planes.

---

## 2. Sheet 2 (`02_无颜色_有毛发` — ZBrush Gray Clay With Hair & Eyebrows)

- **Inputs**: `[Sheet 1 raw 1344x756 image]`
- **Prompt Structure**:
  > Convert this 5-view colored ZBrush high-poly head turnaround into a **100% pixel-registered pure monochrome neutral gray ZBrush MatCap Gray / KeyShot digital sculpting clay high-poly render (`#8E9196` matte clay on uniform `#26282C` charcoal-gray background)**. Keep 100% identical 5 head positions, sizes, angles (`0°, 45°, 90°, 135°, 180°`), neck cuts, and facial proportions. Remove all color completely (including pure monochrome gray clay eyeballs/sculpted eyelids), while preserving all sculpted 3D clay relief of the hairstyle, eyebrows, facial hair (if any), and fine ZBrush skin micro-pores.

---

## 3. Sheet 3 (`03_有颜色_无毛发` — Hairless, Eyebrow-less & Eyelash-less Colored Bare Head)

- **Inputs**: `[Sheet 1 raw 1344x756 image]`
- **Prompt Structure**:
  > Convert this 5-view colored ZBrush high-poly head turnaround into a **100% pixel-registered COMPLETELY HAIRLESS, EYEBROW-LESS, AND EYELASH-LESS bare-head ZBrush colored skin high-poly render** on the exact same `#26282C` background. Keep 100% identical 5 head positions, sizes, angles (`0°, 45°, 90°, 135°, 180°`), skull/face anatomy, eyeball gaze, ears, lips, studio lighting, and skin tone. **COMPLETELY REMOVE ALL HAIR EVERYWHERE**: (1) Remove 100% of scalp hair and sideburns across all 5 views, revealing a smooth, seamless bald anatomical cranium matching his forehead skin tone with ZERO stubble and ZERO hairline shadow boundary; (2) **COMPLETELY REMOVE ALL EYEBROW HAIRS**, leaving smooth bare supraorbital brow-ridge skin; (3) **COMPLETELY REMOVE ALL UPPER AND LOWER EYELASHES AND DARK LASH-LINE FRINGE/SHADOWS**, revealing clean, naked anatomical upper and lower eyelid margins/waterlines (`裸露干净的上下眼睑缘皮肤`); (4) Remove all mustache/beard/stubble, leaving 100% clean-shaven bare upper lip and chin skin.

---

## 4. Sheet 4 (`04_无颜色_无毛发` — Hairless, Eyebrow-less & Eyelash-less ZBrush Gray Clay Bare Skull)

- **Inputs**: `[Sheet 3 raw 1344x756 image, Sheet 2 raw 1344x756 image]`
- **Prompt Structure**:
  > Combine the exact hairless, eyebrow-less, eyelash-less, clean-shaven bare-head 5-view geometry of Image 1 with the pure monochrome neutral `#8E9196` ZBrush / KeyShot digital gray sculpting clay material and lighting of Image 2 on `#26282C` charcoal-gray background. Keep 100% pixel-for-pixel registration across all 5 angles (`0°, 45°, 90°, 135°, 180°`), monochrome sculpted gray clay eyeballs, clean naked sculpted upper and lower eyelid rims, fine ZBrush skin micro-pores, and **ZERO scalp hair, ZERO hairline boundary, ZERO eyebrows, ZERO upper/lower eyelashes, and ZERO facial hair anywhere**.

---

## 5. Sheet 5 (`05_无阴影纯色Albedo` — Shadowless Unlit Pure Flat Skin Albedo)

- **Inputs**: `[Sheet 3 raw 1344x756 image]`
- **Prompt Structure**:
  > Convert this 5-view colored hairless, eyebrow-less, and eyelash-less bare-head turnaround into a **100% UNLIT, SHADOWLESS, SPECULAR-FREE PURE FLAT DIFFUSE SKIN ALBEDO / BASECOLOR MAP (`ZBrush Flat Color` / cross-polarized delighted photogrammetry Albedo)** on the exact same `#26282C` background with 100% pixel-for-pixel silhouette registration across all 5 angles (`0°, 45°, 90°, 135°, 180°`). Completely remove ALL directional key/rim lighting, ALL cast shadows under brow/nose/eyelids/lips/ears/chin/neck, ALL ambient occlusion darkening, ALL glossy white specular highlights, and ensure **ZERO eyelashes or dark lash-line shadows** remain on the naked eyelid rims—leaving ONLY flat, evenly illuminated intrinsic bare skin BaseColor with subtle natural cheek/nose/ear/lip chroma zones.
