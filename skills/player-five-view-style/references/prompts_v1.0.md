# 生成和修改提示词 v1.0

用真实人物信息替换花括号。头部任务组合「机位」与一个任务段，按需要加「无毛发」。已有五视图时明确附上当轮底稿。不要依赖模型在新会话里记住上一次的图。要做固有色时，再选 [固有色模板](albedo_v1.0.md) 中相应段落，删去所有摄影灯光和灰模要求。

## 机位

> Produce exactly ONE horizontal sheet of FIVE orthographic views of the same person. From left to right, straight front, three-quarter with the nose pointing 45 degrees toward screen LEFT, full profile nose LEFT, full profile nose RIGHT, straight BACK. Same head scale and neutral closed-mouth expression. Align anatomical crown, eyes, nose, chin, ears and a clean mid-neck cut. Keep entire crowns and ears, small clear gaps, no shoulders, shirt, labels, borders, floor or shadows on the plain charcoal background. Preserve the source sheet's aspect ratio, framing and silhouettes when editing. For a new sheet use a wide 4:1 canvas.

## 01 / 03　写实人物底稿

> Build a fresh realistic digital double of {person} at {age or era}. Use {identity files} as the sole evidence for identity, age, eye spacing, eyelids, nose, lips, jaw and skin pigment. Retain {verified distinguishing features}. Use {layout file if available} for scale, poses and placement only. Reconstruct clean, continuous skin, preserving natural changes of pigment. Use soft, broad, even diffuse studio illumination with a cross-polarized appearance. Quiet surface, no sweat, glints, rim lights, crescent dents, repeated impressions, raised pores, etched scratches or texture stamps. Preserve the thickness of the lids, lips, nostrils and ear folds.

有毛发时补充同期发型和胡须约束。无毛发时只加下一段。不要让排版参考中的旧皮肤参与重建。

## 03 / 04 / 05　无毛发限定

> Render the bare skin asset. Scalp hair, eyebrows, lashes, mustache and beard are separate hidden assets. Continue skin over the entire scalp, both bare brow ridges, upper lip and jaw in all views. No dark hair cap, hairline band, stubble tint, eyebrow shape, painted eyeliner or lash roots. Preserve brow bone structure, eyelid margins and any verified mole. Keep each ear and the back of the skull intact.

## 02 / 04　灰模

> Re-render the approved sheet as a matte neutral gray digital clay sculpt. Lock the same face, view order, head scale, expression and cut line. Preserve the input's hair state and the real relief of eyelids, lips, ear folds and nostrils. Use uniform gray material including the eyeballs. No painted pigment or simulated pore relief. Use soft, consistent modeling light without a rim.

## 06　风格迁移

> A is the only source of identity, age, head proportions, skin tone, gaze and layout. Use B only for shape design, plane simplification, brush direction, color relationships and material handling. Keep {individual features}. Design the cheeks and brow with subtle graphic exaggeration while preserving the eye spacing, nasal width, mouth and jaw. Maintain rounded, dimensional eyelids and simplify the tear trough. Paint broad connected planes with decisive directional edges and quiet transitions. Leave room for natural pigment, local temperature shifts and calm areas. Never transfer a reference character's facial identity, ethnicity, hair, tattoos, makeup, scars, markings, jewelry, light rig or rim highlights. Apply the same decisions to matching anatomy in all five views.

若只需要一遍风格化手绘底色，在同一轮加上手绘固有色模板。若用户要看造型受光，再单独出柔光展示图，不将展示图当作最终底色。

## 全身参考

替换头部机位段。50° 为用户希望的双臂外展角度。其他任务按实际指定修改。原全身图只锁定身体比例，姿势由最新指令决定。

> Use the approved head for face, skin pigment and painting style. Create one full-body modeling sheet of the same adult athlete in front, nose-left 45°, left-facing profile, right-facing profile and back views. Match the head to a naturally athletic adult body with a seamless neck. Wear opaque matte dark charcoal boxer briefs, no logos or accessories, bare feet. Use a waist-height orthographic camera and the same scale in all views. Show crowns, fingers, heels and soles within the frame, with aligned crowns and soles and clear gaps. Feet parallel, hip-width apart. In the front and back views, abduct each upper arm about 50° from the downward vertical through its shoulder. Keep elbows relaxed, wrists straight, palms toward thighs and thumbs forward. Rotate the exact same pose in three dimensions. Do not force a frontal angle onto a profile. Widen the canvas when necessary to avoid overlap. Keep a single row, dark gray background, no floor, glare, rim light, cast shadow or text. Preserve connected hand-painted color planes and subtle hue variation.

检查正背面的肩到肘连线与向下垂线夹角。对身体测量，不对画布上整条手臂的外轮廓测量。侧面允许自然投影缩短。需要更宽的画布时优先保全手脚与各人之间的留白。
