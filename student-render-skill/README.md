# Spatial View Render Skill

## 任务说明

本仓库提交一个用于建筑与景观效果图生成的 Codex Skill。Skill 以固定平面、剖面、透视或鸟瞰轴测底图为几何依据，在保持设计结构、投影、相机和裁切不变的前提下，生成材质、光照、天气、景观与人物表现一致的效果图。

Skill 名称：`spatial-view-render`

Skill 入口：

```text
.agents/skills/spatial-view-render/SKILL.md
```

## 仓库结构

```text
student-render-skill/
├── README.md
├── requirements.txt
├── .agents/
│   └── skills/
│       └── spatial-view-render/
│           ├── SKILL.md
│           ├── agents/
│           ├── references/
│           └── scripts/
├── examples/
│   ├── README.md
│   ├── input/
│   │   ├── README.md
│   │   └── cotai-hotel_aerial-axonometric_base.png
│   └── output/      # 实际生成的输出图片
└── tests/
    ├── test-log.md
    ├── T2-prompt.md
    ├── T3-prompt.md
    └── evidence/
        └── T3-missing-input-response.png
```

## 功能

- 支持平面、剖面、透视和鸟瞰轴测效果图；
- 锁定建筑数量、体量、轮廓、高差、间距和关键场地拓扑；
- 保持底图的投影、相机、视角、裁切和画幅；
- 统一整组视图的材质、色板、光线、天气、人物尺度和环境气氛；
- 输出后重新打开图像，进行几何、风格和整组一致性检查；
- 提供 Macau Cotai 高层酒店建筑群的高调鸟瞰轴测预设；
- 提供对比图、叠加图和归一化网格图的辅助审查脚本。

## 依赖

- 支持 Skill 并暴露实时图像生成工具的 Codex 环境；
- Python 3.9 或更高版本；
- Pillow 10 或更高版本。

安装辅助脚本依赖：

```bash
python -m pip install -r requirements.txt
```

本仓库不包含模型权重、API 密钥或 Rhino 工程文件。

## 使用方法

在 Codex 中附上固定底图，并调用：

```text
Use $spatial-view-render to turn this fixed base view into a presentation render.
Preserve the building count, footprints, podium, stairs, seating, paths, water
contacts, camera, projection, crop, and image border. Use pale stone, glass,
matte metal, late-afternoon clear weather, and restrained human activity.
```

使用前应明确：

- 方案编号和修订版本；
- 视图类型；
- 对应的固定底图；
- 相机或投影信息；
- 需要锁定的关键结构；
- 主要材质；
- 单一时间和天气条件；
- 人物活动范围与密度。

多视图提交时，每个视图都必须来自同一方案修订版本，并拥有各自的固定底图。Skill 不会从另一张图推算缺失视图。

## 示例

本仓库使用作者提供的真实测试材料：

- 固定输入：`examples/input/cotai-hotel_aerial-axonometric_base.png`
- 测试 01 输出：`examples/output/澳门路氹酒店群_轴测渲染_01.jpg`
- 测试 02 输出：`examples/output/spatial-view-render_T2_night_material_v2.png`

固定输入的文件尺寸、SHA-256、复测步骤和验收条件见 `examples/input/README.md`。两次测试的具体画幅、效果表现和几何检查记录在 `tests/test-log.md`。

## 图像审查

```bash
python .agents/skills/spatial-view-render/scripts/make_review_sheets.py \
  --pair test-01 "examples/input/cotai-hotel_aerial-axonometric_base.png" \
  "examples/output/澳门路氹酒店群_轴测渲染_01.jpg" \
  --pair test-02 "examples/input/cotai-hotel_aerial-axonometric_base.png" \
  "examples/output/spatial-view-render_T2_night_material_v2.png" \
  --out-dir "tests/review" --strict
```

审查图只作为诊断材料，不是最终效果图。当前源图与两张成果图宽高比不同，因此 `--strict` 检查会失败；具体结果见测试记录。

## 限制

- 没有底图时不生成缺失视图，也不替代另一版方案；
- AI 图像生成可能出现几何漂移，必须在输出后重新打开并逐项检查；
- 提示词、试运行或工具返回信息不等同于成功生成；
- 连续两次定向修正后仍移动锁定锚点时，应停止并要求更换底图或调整流程；
- 项目预设只适用于其声明的项目，不应套用于无关场景；
- 不保证不同模型或不同日期生成完全相同的图像。

## 开源许可

仓库负责人需要在公开发布前确定并添加 `LICENSE` 文件。
