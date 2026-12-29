# Image Prompt Templates v1.2 for 5-Angle ZBrush Head Turnarounds

Use these prompts with `image-generator` (`AspectRatio: "21:9"` preferred ultra-wide native canvas for 5 side-by-side heads so minimal top/bottom empty background is generated—fall back to `"16:9"` only if `"21:9"` is unavailable; sequential 1-call-at-a-time execution, passing a single `<250 KB` JPEG reference board/input).

---

## 1. Master Anchor Sheet 1 (`01_有颜色_有毛发`)

- **Inputs**: Single `<250 KB` age-pure, text-free, watermark-free 6-panel face reference board (`[master_6ref_collage.jpg]`).
- **Prompt Structure**:
  > Ultra-high-resolution 21:9 ultra-wide ZBrush / KeyShot / Marmoset Toolbag High-Poly 3D Character Head Sculpt HD Studio Render turnaround sheet showing **5 aligned orthographic turnaround angles** of **[CHARACTER NAME, EXACT AGE & ERA]**:
  > 1. **Exact Era Likeness & Anatomy**: Strictly match the [AGE]-year-old facial bone structure and soft tissue in the reference images ([describe brow ridge, eyelid fold/gaze, under-eye tightness, nasal bridge/tip/alae, cheekbone-to-jaw transition, chin shape, and closed neutral lip shape]). Neutral relaxed closed-mouth expression.
  > 2. **Hair, Eyebrows & Era-Accurate Facial Hair (`有毛发`)**: [Describe exact hairstyle leaving forehead/ears/jawline clean, natural continuous eyebrows without accidental shaved slits, and exact facial hair or 100% clean-shaven skin].
  > 3. **ZBrush High-Poly Bare-Neck Sculpt Style (Massive Head Occupancy)**: True 3D sculpted head + mid-neck mesh with realistic skin polypaint/subsurface shader, smooth youthful natural skin without embossed pore patterns and soft diffuse studio lighting. **Slice cleanly at cylindrical mid-neck (narrower than ear-to-ear width—NO shoulders, NO chest pedestal, NO shirt/collar!)** on a solid uniform `#26282C` dark charcoal-gray ZBrush viewport background, zero text or grid lines.
  > 4. **5-Angle Horizontal Orthographic Row (Full-Canvas Tight Framing)**: From left to right in ONE tight horizontal row filling both the horizontal width and vertical height of the ultra-wide frame (~5% top/bottom margin so zero hair or neck is clipped and minimal top/bottom background is wasted): **0° Direct Front | 45° Front Three-Quarter | 90° True Side Profile | 135° Rear Three-Quarter | 180° Direct Back**, with strict horizontal alignment of crown, brow, eye, ear, nose, chin, and neck-cut planes.

---

## 2. Sheet 2 (`02_无颜色_有毛发` — ZBrush Gray Clay With Hair & Eyebrows)

- **Inputs**: `[Sheet 1 raw 1344x756 image]`
- **Prompt Structure**:
  > Convert this 5-view colored ZBrush high-poly head turnaround into a **100% pixel-registered pure monochrome neutral gray ZBrush MatCap Gray / KeyShot digital sculpting clay high-poly render (`#8E9196` matte clay on uniform `#26282C` charcoal-gray background)**. Keep 100% identical 5 head positions, sizes, angles (`0°, 45°, 90°, 135°, 180°`), neck cuts, and facial proportions. Remove all color completely (including pure monochrome gray clay eyeballs/sculpted eyelids), while preserving all sculpted 3D clay relief of the hairstyle, eyebrows, facial hair (if any), and fine ZBrush skin micro-pores.

---

## 3. Sheet 03 · hairless realistic skin

Use the clean identity anchor. Select the same layout for every pass. If a generated source has repetitive skin texture, return to original photos and lock identity, poses and age from those instead. Read [skin QA](skin_albedo_v1.0.md).

> Reconstruct the same [PERSON, ERA] with [LOCKED FIVE-VIEW ORDER], identical proportions, expression, ears and neck cut on uniform charcoal. Preserve the person's actual rich skin color, subtle broad pigment variations and characteristic marks. Smooth, clean, realistic skin, diffused cross-polarized studio lighting with delicate modeling and strong neutral fill. No specular hotspots. Seamless scalp to forehead and nape. No hair, hairline boundary, stubble, beard shadow, mustache, eyebrows, lashes or eyeliner. Keep bare eyelid rims and volume. Continuous skin across head, temples, cheeks, chin, jaw and neck without any texture overlay, etched lines, scaly ridges or indentations.

---

## 4. Sheet 4 (`04_无颜色_无毛发` — Hairless, Eyebrow-less & Eyelash-less ZBrush Gray Clay Bare Skull)

- **Inputs**: `[Sheet 3 raw 1344x756 image, Sheet 2 raw 1344x756 image]`
- **Prompt Structure**:
  > Combine the exact hairless, eyebrow-less, eyelash-less, clean-shaven bare-head 5-view geometry of Image 1 with the pure monochrome neutral `#8E9196` ZBrush / KeyShot digital gray sculpting clay material and lighting of Image 2 on `#26282C` charcoal-gray background. Keep 100% pixel-for-pixel registration across all 5 angles (`0°, 45°, 90°, 135°, 180°`), monochrome sculpted gray clay eyeballs, clean naked sculpted upper and lower eyelid rims, fine ZBrush skin micro-pores, and **ZERO scalp hair, ZERO hairline boundary, ZERO eyebrows, ZERO upper/lower eyelashes, and ZERO facial hair anywhere**.

---

## 5. Sheet 05 · unlit diffuse color estimate

Use one approved 03. Keep native aspect and spacing. If the model invents repetitive texture, regenerate using the smooth finish below. Preserve a clean 05 as a new color anchor when relighting 03. Check [color and alignment](skin_albedo_v1.0.md).

> Output the unlit diffuse color pass only. Match the same five positions, outline, anatomy, ears, eyelid margins, neck, bare scalp and background. Use the subject's non-glossy mid-cheek color, preserving deep skin tones and subtle broad variations in pigment, lip color, and actual identifying marks. Completely smooth matte color, broad seamless transitions, no visible grain, repeated marks, embossed texture, normals, AO or stubble. Remove all shiny reflections from the nose, forehead, scalp, cheeks, lips and eyes. Then compensate for diffuse illumination and shadows under the brow, nose, ears, jaw and neck. Keep the neck and jaw consistent with the cheek. Preserve pigment variation and natural lip contrast. No whitening, gray cast, hue shift, outlines or dark band under the chin. No hair, beard, eyebrows, lashes or lash shadows. Keep the original camera projection. No UV unwrap, captions or comparison panels.
