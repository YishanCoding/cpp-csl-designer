---
name: cpp-csl-designer
description: Use when designing App Store CPP (Custom Product Pages) or Google Play CSL (Custom Store Listings). Conversational input (design direction + reference images) → GPT Image 2.0 prompts (2+1 for CPP / 2+2 for CSL) + store copy → Lark review doc. Triggers for "做CPP", "做CSL", "商店截图设计", "优化商店转化率截图", "为这个App做CPP", "Google Play CSL设计".
---

# cpp-csl-designer

## 概述

6 步对话闭环，支持 App Store CPP（2+1）和 Google Play CSL（2+2）：

1. **选平台 + App 信息**
2. **设计方向输入**（文字描述 + 参考图）
3. **推断 design.md**（design tokens 确认）
4. **生成 plan.json**（截图计划 + 文案确认）
5. **输出 prompts.md**（用户在 ChatGPT GPT Image 2.0 逐屏生图）
6. **接收图片 → R2 上传 → 飞书 review 文档**

**设计规范参考：**`references/design-spec-appstore.md` / `references/design-spec-googleplay.md` / `references/best-practices.md`

**JuJuBit 品牌约束（每次必读）：**
- 主色 `#FF5A11`，字体 Bebas Neue（标题）+ Outfit（正文）
- 场景三档：2A 暖影电影 / 2B 暗黑神话 / 2C 白底实用
- Hero 标题 140pt / 副标题 52pt / Kicker 36pt（基于 1290px 宽）

---

## Step 1：选平台 + App 信息

用 AskUserQuestion 一次问：
- 平台（App Store CPP / Google Play CSL）
- App 信息（App Store ID/URL 或 GP 包名）

---

## Step 2：设计方向输入

用 AskUserQuestion 一次问：
- 设计方向（文字描述，如"毕业季"、"暗黑 DnD 主题"）
- 参考图路径（1-5 张，可空）
- 目标受众（可空）
- 品牌色是否有变（默认 #FF5A11，可空）

---

## Step 3：推断 design.md

根据设计方向 + 参考图推断：`scene`（2A/2B/2C）、`tone`、`font_style`（固定 bebas-neue+outfit）

生成 draft design.md 给用户确认，确认后落盘：
```
~/Desktop/cpp-csl/<platform>-<slug>-<YYYYMMDD>/design.md
```

校验：
```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/python -c "
import frontmatter
from scripts.validate import validate_design_md
design = frontmatter.load('<path>/design.md')
validate_design_md(design.metadata)
print('✓ design.md valid')
"
```

---

## Step 4：生成 plan.json（分平台）

### CPP（App Store）— 策略 2+1

生成 plan.json 草案：
- `panorama`：slot [1,2]，2580×2796，headline（≤30 chars），scene，gpt_prompt
- `feature_screen`：slot 3，type，headline（≤25 chars），gpt_prompt
- `default_overlays`：slot 4-10，每张 headline（≤25 chars）
- `copy`：`promotional_text`（≤170 chars）+ `cpp_name`（≤30 chars）

### CSL（Google Play）— 策略 2+2

生成 plan.json 草案：
- `feature_graphic`：1024×500，headline（≤20 chars），scene，gpt_prompt
- `panorama`：slot [1,2]，2160×1920，headline（≤30 chars），gpt_prompt
- `feature_screens`：slot 3（feature）+ slot 4（benefit_cta），各含 headline（≤25 chars）+ gpt_prompt
- `default_overlays`：slot 5-8，每张 headline（≤25 chars）
- `copy`：`short_description`（≤80 chars）+ `full_description`（≤4000 chars）

确认后落盘并校验：
```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/python -c "
import json
from scripts.validate import validate_plan_json
plan = json.load(open('<path>/plan.json'))
validate_plan_json(plan, '<platform>')
print('✓ plan.json valid')
"
```

---

## Step 5：输出 prompts.md → 用户生图

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/python -m scripts.build_prompts \
  --design-md "<path>/design.md" \
  --plan-json "<path>/plan.json" \
  --out "<path>/prompts.md"
```

告知用户操作步骤：

> 1. 打开 ChatGPT，切换到 **GPT Image 2.0** 模型
> 2. 按 prompts.md 顺序操作：
>    - **Panorama**：粘贴 prompt，要求输出宽图（CPP: 2580×2796 / CSL: 2160×1920）
>    - 下载宽图，按裁切指令切成两张，命名 Screen01.png / Screen02.png
>    - **Feature Screen(s)**：各屏单独 prompt，下载命名 Screen03.png（CSL 加 Screen04.png）
>    - **Feature Graphic**（CSL only）：独立 prompt，下载命名 FeatureGraphic.png
> 3. 所有 PNG 放入 `~/Downloads`，完成后告诉我「导好了」

---

## Step 6：接收图片 → R2 上传 → 飞书 review 文档

### 6a：Import PNGs

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/python -c "
from scripts.import_pngs import import_pngs
from pathlib import Path
dst = Path('<path>/frames/v1')
# CPP（3张）
moved = import_pngs(Path.home()/'Downloads', dst, r'^Screen0[1-3]\.png$', 3)
# CSL（4张 + Feature Graphic）
# moved = import_pngs(Path.home()/'Downloads', dst, r'^(Screen0[1-4]|FeatureGraphic)\.png$', 5)
for p in moved: print(p)
"
```

### 6b：R2 上传

```bash
SLUG="<slug>" && VER="v1"
for f in <path>/frames/v1/*.png; do
  bash ~/.claude/skills/cpp-csl-designer/scripts/r2_upload.sh \
    "$f" "$SLUG" "$VER" "$(basename $f)"
done
```

### 6c：飞书 review 文档

```bash
bash ~/.claude/skills/cpp-csl-designer/scripts/lark_doc.sh \
  create "【CPP/CSL】<App> - <设计方向> - <Date>" \
  "<path>/review.md"
```

---

## 错误处理

- 文案超限：validate_plan_json 拒绝生成（promotional_text/short_description）
- R2/Lark 失败：3-strike 规则 → BLOCKED
- 图片数量不符：MissingFiles 异常 → 提示用户检查 ~/Downloads

## 反馈循环（v2+）

修改 plan.json → 重跑 build_prompts → 用户重新生图对应屏 → import_pngs 到 frames/v2/ → R2 上传 → lark_doc.sh update
