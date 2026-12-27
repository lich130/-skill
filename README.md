# ZBrush Multi-View Head Turnaround & Albedo Skill (`zbrush-head-turnaround`)

Google Antigravity 3D 角色头部多角度正交转面图、ZBrush 高模（有色/灰模 × 带毛发/无毛发去眉去睫毛）、无阴影纯色 Albedo 固有色贴图生成、8K 满画布黄金比例 (`8192×2560`, `16:5 = 3.2:1`) 精度重建与每张图五视角独立自动裁切 Skill。

## 目录结构

```text
zbrush-head-turnaround/
├── SKILL.md                                  # Antigravity Skill 主规范与五阶段执行流程
├── references/
│   └── prompt_templates.md                   # 五张图标准 Nano Banana 3 生图提示词模板
└── scripts/
    └── master_and_split_turnaround.py        # 8K 边缘冲击去模糊、微毛孔重建、纯色 Albedo 解算、每张图 5 视角独立裁切与 C 盘清理脚本
```

## 安装方法（全局生效）

直接将本仓库克隆到 Antigravity 的全局 `skills` 目录即可在所有对话中自动识别并激活：

```powershell
git clone https://github.com/lich130/-skill.git "$HOME\.gemini\config\skills\zbrush-head-turnaround"
```

## 产出规格（每次共 5 张 `8192×2560` 满画布 8K 合图 + 25 张独立单视角图）

1. **`01_<角色>_5角度ZBrush高模_有颜色_有毛发_8192x2560.png`**：带头发、眉毛、睫毛及对应时期胡须/胡茬的彩色 ZBrush 高模高清渲染（去肩膀去衣物，纯头部+中段颈部几何平切，`16:5 = 3.2:1` 黄金满画布比例，无上下多余废边）。
2. **`02_<角色>_5角度ZBrush高模_无颜色_有毛发_8192x2560.png`**：像素级对齐的单色 ZBrush 雕塑灰泥高模（保留毛发与眉毛立体雕刻细节）。
3. **`03_<角色>_5角度ZBrush高模_有颜色_无毛发_8192x2560.png`**：像素级对齐的纯净光头彩色裸头高模（**彻底去除头发、发际线阴影、眉毛、上下睫毛与全部胡须**）。
4. **`04_<角色>_5角度ZBrush高模_无颜色_无毛发_8192x2560.png`**：像素级对齐的纯粹头骨五官解剖级 ZBrush 灰模 + 灰泥眼球子工具（**无头发、无眉毛、无上下睫毛、无胡须**）。
5. **`05_<角色>_5角度_无阴影纯色Albedo_8192x2560.png`**：无光照、无阴影、无高光的纯色皮肤 Albedo 固有色贴图参考（内置连续光照包络去光算法兜底）。
6. **`单视角裁切_每张5视角/`（共 `5 × 5 = 25` 张 PNG）**：自动将上述**每一张合图**分别按二维连通域主体隔离裁切为 `01_0deg_正面`、`02_45deg_斜侧45度`、`03_90deg_正侧面`、`04_135deg_侧后45度`、`05_180deg_正背面` 5 张统一尺寸的正交对齐单视角图片，可直接导入 ZBrush `Image Plane / Spotlight` 或 Maya 参考平面叠层使用。
