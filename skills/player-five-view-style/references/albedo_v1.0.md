# 深肤色与手绘固有色返修 v1.0

## 先判断什么该留下

| 看到的现象 | 处理方式 |
|---|---|
| 眼睑、耳廓、鼻翼和唇周有稳定的暖冷变化，痣随同一皮肤区域转动 | 保留。以不发亮的面颊中间色对照，只比较相近区域，禁止按族群套固定色值 |
| 额头两侧、耳缘或后脑一整圈发亮，鼻尖反白，嘴唇有亮线 | 去掉灯光、环境反射和镜面。关闭 HDRI 不能消除已经画进底色的光带 |
| 鼻下、下巴到颈部、耳后、发际线有与遮挡一致的深色边界 | 去投影、遮蔽和发丝残影，保留鼻孔、耳道和唇缝的结构辨识度 |
| 颜色全被抹平，眼下、颧骨和下巴失去形体 | 补相对冷暖与克制的手绘素描层次，禁止加轮廓光来找体积 |
| 指甲印、重复弧坑、压花毛孔在多个部位出现 | 停用有问题的皮肤参考，用同期照片重画，原图仅说明排版。不要靠提高分辨率掩盖 |

转台对照能帮助判断外部光照。固定光、随头旋转的光或已烘焙的阴影也可能看似稳定。没有独立通道时一律称为固有色估计或手绘底色参考。

## 05R · 写实固有色

> Convert the entire approved sheet into an unlit skin Base Color estimate. Keep the exact five views, shape, scale, skin depth, identifying pigment, lips, eyelids, ears and background. Reconstruct the underlying pigment where light or shadow covered it. Use diffuse mid-cheek skin as a comparison sample. Keep subtle natural pigment and local color variation without whitening or a uniform brown fill. No directional shading, rim, HDRI response, specular spot, eye glint, reflection, AO, cast shadow or falloff on the neck. No invented freckles, etched texture, scars, crescent dents or raised pores. Preserve anatomical boundaries. Bare skin everywhere when the input is hairless.

## 05P · 手绘固有色

> Paint the character's unlit, hand-painted game base color across all five views. Keep A's actual pigment depth, age and identity. Preserve natural pigment accumulation and local shifts between warm red-brown, muted umber and subtle cooler plum where supported by A. Use B for broad purposeful strokes, relative temperature and restrained value design. Give form through controlled painted relationships tied to anatomy. Paint skin all the way to the silhouette in its local hue. Remove both bright temple strips, crown halo, cheek and ear rim, silver jaw edge, backlight, specular glints on nose, lips and eyes, hard nose and chin shadows, reflected colors from jewelry, baked occlusion and neck gradients. Keep soft color variation inside the darker planes. Never flatten, bleach or add shine. Preserve all five silhouettes, positions and background.

## 三轮局部修正

每轮只挑当前缺陷对应的一段。原图身份与机位的优先级最高。先取消与本轮矛盾的旧提示，例如之前的“加密方笔”。当眉毛、胡须突然回生时，先退回最近的干净人物底稿，再参考满意的平面局部。

**鼻子、眼底与下巴太碎。** 参考图只看行笔方向。红框和边缘光不进入新图。

> Replace the small stair-step fragments under the eyes and on the nose. Keep one curved lower-lid thickness and a single muted cool brown wedge below, tapering outward. Simplify the tear trough. Use one continuous bridge plane, one long side plane on each side and a short unbroken arc at each nostril. Preserve the width and fullness of the tip. Sweep a broad cheek plane upward toward the ear. Finish the chin with a single quiet horizontal plane. Give a stroke one clear edge and one softened transition. No tiled squares, hatch marks, little triangles, copied annotations or dents.

**额头笔触过多。** 用低反差局部控制笔数。先看缩略图，再看原尺寸。

> Repaint the forehead from above the brow ridge to the crown as a single calm, matte field of warm skin pigment. Preserve very gradual hue changes and the verified central mole if present. Let one broad low-contrast plane turn at each temple. Remove horizontal brush rows, rectangular patches, arc bands and pale forehead corners. No central shine, bright side strips or outline. Keep the rest of the head unchanged across all views.

**无毛发版长回眉毛或上唇发灰。** 横排四张可见脸均复查。

> The dark hair shapes are a regression. On all four visible faces replace both eyebrow shapes and the mustache tint with continuous neighboring skin pigment. Keep the brow bone, eyelid thickness, lip shape and verified identifying marks. No drawn arches, stubble, dark lash roots or bald-cap edge. Do not change the underlying features, skin depth, hand-painted planes, view order, composition or background.

## 交付前判定

先看缩略图有无一圈亮边，再在原尺寸对照正面、斜面、左右侧与后脑。只要明显亮边、投影、碎笔、增生毛发或凹痕仍在，就标记待修。报告具体位置，区分“可继续迭代的底稿”和“通过验收的结果”。即使外观合格，也不能把单张生成图称为精确的交叉偏振测量或 UV 贴图。
