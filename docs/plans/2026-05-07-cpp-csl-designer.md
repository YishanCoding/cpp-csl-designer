# cpp-csl-designer Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a new `cpp-csl-designer` Claude Code skill that takes a design direction + reference images and outputs GPT Image 2.0 prompts + store copy for App Store CPP (2+1 strategy) and Google Play CSL (2+2 strategy), culminating in a Lark review document.

**Architecture:** Single `SKILL.md` entry point with shared input phase (Steps 1-4) that branches into CPP or CSL flows at Step 5. Python scripts handle schema validation and prompt building; Jinja2 templates render the final prompts.md and Lark review doc. Scripts are reused/adapted from `appstore-aso-product-page-design` where possible.

**Tech Stack:** Python 3.11+, Jinja2, python-frontmatter, jsonschema, pytest; bash for r2_upload + lark_doc; lark-cli for Lark doc creation.

---

## Task 1: Create Skill Directory Structure + pyproject.toml

**Files:**
- Create: `~/.claude/skills/cpp-csl-designer/pyproject.toml`
- Create: `~/.claude/skills/cpp-csl-designer/scripts/__init__.py`
- Create: `~/.claude/skills/cpp-csl-designer/tests/__init__.py`

**Step 1: Create directory tree**

```bash
mkdir -p ~/.claude/skills/cpp-csl-designer/{scripts,schemas,templates,references,tests,docs/plans}
touch ~/.claude/skills/cpp-csl-designer/scripts/__init__.py
touch ~/.claude/skills/cpp-csl-designer/tests/__init__.py
```

**Step 2: Write pyproject.toml**

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.backends.legacy:build"

[project]
name = "cpp_csl_designer"
version = "1.0.0"
requires-python = ">=3.11"
dependencies = [
    "jinja2>=3.1",
    "python-frontmatter>=1.1",
    "jsonschema>=4.23",
]

[project.optional-dependencies]
dev = ["pytest>=8", "pytest-cov"]

[tool.setuptools.packages.find]
where = ["."]
include = ["scripts*"]
```

**Step 3: Create venv and install**

```bash
cd ~/.claude/skills/cpp-csl-designer
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"
```

Expected: `Successfully installed cpp-csl-designer-1.0.0`

**Step 4: Verify**

```bash
.venv/bin/python -c "import jinja2, frontmatter, jsonschema; print('deps ok')"
```

Expected: `deps ok`

---

## Task 2: Write JSON Schemas (design.md + plan-cpp + plan-csl)

**Files:**
- Create: `~/.claude/skills/cpp-csl-designer/schemas/design_md_schema.json`
- Create: `~/.claude/skills/cpp-csl-designer/schemas/plan_cpp_schema.json`
- Create: `~/.claude/skills/cpp-csl-designer/schemas/plan_csl_schema.json`

**Step 1: Write design_md_schema.json**

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "design.md frontmatter",
  "type": "object",
  "required": ["app_name", "platform", "design_direction", "primary_color", "scene"],
  "properties": {
    "app_name":          { "type": "string" },
    "platform":          { "enum": ["appstore", "googleplay"] },
    "design_direction":  { "type": "string" },
    "primary_color":     { "type": "string", "pattern": "^#[0-9A-Fa-f]{6}$" },
    "accent_color":      { "type": "string", "pattern": "^#[0-9A-Fa-f]{6}$" },
    "font_style":        { "type": "string" },
    "tone":              { "type": "string" },
    "scene":             { "enum": ["2A", "2B", "2C"] },
    "target_audience":   { "type": "string" }
  }
}
```

**Step 2: Write plan_cpp_schema.json**

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "plan.json (CPP)",
  "type": "object",
  "required": ["strategy", "panorama", "feature_screen", "default_overlays", "copy"],
  "properties": {
    "strategy": { "const": "2+1" },
    "panorama": {
      "type": "object",
      "required": ["slot", "width", "height", "headline", "scene", "gpt_prompt"],
      "properties": {
        "slot":       { "type": "array", "items": {"type": "integer"}, "minItems": 2, "maxItems": 2 },
        "width":      { "const": 2580 },
        "height":     { "const": 2796 },
        "headline":   { "type": "string", "maxLength": 30 },
        "scene":      { "enum": ["2A", "2B", "2C"] },
        "gpt_prompt": { "type": "string" }
      }
    },
    "feature_screen": {
      "type": "object",
      "required": ["slot", "type", "headline", "gpt_prompt"],
      "properties": {
        "slot":       { "type": "integer" },
        "type":       { "enum": ["feature_grid", "benefit_hero", "ui_showcase"] },
        "headline":   { "type": "string", "maxLength": 25 },
        "gpt_prompt": { "type": "string" }
      }
    },
    "default_overlays": {
      "type": "array",
      "minItems": 7,
      "maxItems": 7,
      "items": {
        "type": "object",
        "required": ["slot", "headline"],
        "properties": {
          "slot":     { "type": "integer", "minimum": 4, "maximum": 10 },
          "headline": { "type": "string", "maxLength": 25 },
          "sub":      { "type": "string" }
        }
      }
    },
    "copy": {
      "type": "object",
      "required": ["promotional_text", "cpp_name"],
      "properties": {
        "promotional_text": { "type": "string", "maxLength": 170 },
        "cpp_name":         { "type": "string", "maxLength": 30 }
      }
    }
  }
}
```

**Step 3: Write plan_csl_schema.json**

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "plan.json (CSL)",
  "type": "object",
  "required": ["strategy", "feature_graphic", "panorama", "feature_screens", "default_overlays", "copy"],
  "properties": {
    "strategy": { "const": "2+2" },
    "feature_graphic": {
      "type": "object",
      "required": ["size", "headline", "scene", "gpt_prompt"],
      "properties": {
        "size":       { "const": "1024x500" },
        "headline":   { "type": "string", "maxLength": 20 },
        "scene":      { "enum": ["2A", "2B", "2C"] },
        "gpt_prompt": { "type": "string" }
      }
    },
    "panorama": {
      "type": "object",
      "required": ["slot", "width", "height", "headline", "gpt_prompt"],
      "properties": {
        "slot":       { "type": "array", "items": {"type": "integer"}, "minItems": 2, "maxItems": 2 },
        "width":      { "const": 2160 },
        "height":     { "const": 1920 },
        "headline":   { "type": "string", "maxLength": 30 },
        "gpt_prompt": { "type": "string" }
      }
    },
    "feature_screens": {
      "type": "array",
      "minItems": 2,
      "maxItems": 2,
      "items": {
        "type": "object",
        "required": ["slot", "type", "headline", "gpt_prompt"],
        "properties": {
          "slot":       { "type": "integer" },
          "type":       { "enum": ["feature", "benefit_cta"] },
          "headline":   { "type": "string", "maxLength": 25 },
          "gpt_prompt": { "type": "string" }
        }
      }
    },
    "default_overlays": {
      "type": "array",
      "minItems": 4,
      "maxItems": 4,
      "items": {
        "type": "object",
        "required": ["slot", "headline"],
        "properties": {
          "slot":     { "type": "integer", "minimum": 5, "maximum": 8 },
          "headline": { "type": "string", "maxLength": 25 }
        }
      }
    },
    "copy": {
      "type": "object",
      "required": ["short_description", "full_description"],
      "properties": {
        "short_description": { "type": "string", "maxLength": 80 },
        "full_description":  { "type": "string", "maxLength": 4000 }
      }
    }
  }
}
```

---

## Task 3: Write validate.py + Tests

**Files:**
- Create: `~/.claude/skills/cpp-csl-designer/scripts/validate.py`
- Create: `~/.claude/skills/cpp-csl-designer/tests/test_validate.py`

**Step 1: Write failing tests**

File: `tests/test_validate.py`

```python
import pytest
from scripts.validate import validate_design_md, validate_plan_json, ValidationError

VALID_DESIGN = {
    "app_name": "JuJuBit",
    "platform": "appstore",
    "design_direction": "毕业季",
    "primary_color": "#FF5A11",
    "scene": "2A",
}

VALID_CPP_PLAN = {
    "strategy": "2+1",
    "panorama": {
        "slot": [1, 2], "width": 2580, "height": 2796,
        "headline": "Graduate in Style", "scene": "2A",
        "gpt_prompt": "some prompt"
    },
    "feature_screen": {
        "slot": 3, "type": "feature_grid",
        "headline": "AI Does The Work", "gpt_prompt": "some prompt"
    },
    "default_overlays": [
        {"slot": i, "headline": f"Feature {i}"} for i in range(4, 11)
    ],
    "copy": {
        "promotional_text": "Graduation season is here. Design yours.",
        "cpp_name": "JuJuBit - Grad Season"
    }
}

VALID_CSL_PLAN = {
    "strategy": "2+2",
    "feature_graphic": {
        "size": "1024x500", "headline": "Design Anything",
        "scene": "2A", "gpt_prompt": "some prompt"
    },
    "panorama": {
        "slot": [1, 2], "width": 2160, "height": 1920,
        "headline": "Create What You Love", "gpt_prompt": "some prompt"
    },
    "feature_screens": [
        {"slot": 3, "type": "feature", "headline": "AI Magic", "gpt_prompt": "prompt"},
        {"slot": 4, "type": "benefit_cta", "headline": "Ship It Fast", "gpt_prompt": "prompt"},
    ],
    "default_overlays": [
        {"slot": i, "headline": f"Feature {i}"} for i in range(5, 9)
    ],
    "copy": {
        "short_description": "AI-powered custom collectibles. Describe it, we build it.",
        "full_description": "JuJuBit turns your ideas into collectibles.\n\nStep 1: Describe it.\nStep 2: AI designs it.\nStep 3: We ship it."
    }
}

def test_valid_design_md_passes():
    validate_design_md(VALID_DESIGN)  # should not raise

def test_design_md_missing_required_raises():
    bad = {k: v for k, v in VALID_DESIGN.items() if k != "scene"}
    with pytest.raises(ValidationError):
        validate_design_md(bad)

def test_design_md_bad_color_raises():
    bad = {**VALID_DESIGN, "primary_color": "orange"}
    with pytest.raises(ValidationError):
        validate_design_md(bad)

def test_valid_cpp_plan_passes():
    validate_plan_json(VALID_CPP_PLAN, "appstore")

def test_valid_csl_plan_passes():
    validate_plan_json(VALID_CSL_PLAN, "googleplay")

def test_cpp_promotional_text_too_long_raises():
    bad = {**VALID_CPP_PLAN, "copy": {"promotional_text": "x" * 171, "cpp_name": "JuJuBit"}}
    with pytest.raises(ValidationError, match="promotional_text"):
        validate_plan_json(bad, "appstore")

def test_csl_short_description_too_long_raises():
    bad = {**VALID_CSL_PLAN, "copy": {**VALID_CSL_PLAN["copy"], "short_description": "x" * 81}}
    with pytest.raises(ValidationError, match="short_description"):
        validate_plan_json(bad, "googleplay")
```

**Step 2: Run tests — verify they fail**

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/pytest tests/test_validate.py -v
```

Expected: `ModuleNotFoundError: No module named 'scripts.validate'`

**Step 3: Write validate.py**

```python
import json
import datetime
from pathlib import Path
import jsonschema

SCHEMA_DIR = Path(__file__).parent.parent / "schemas"

class ValidationError(Exception):
    pass

def _load_schema(name: str) -> dict:
    return json.loads((SCHEMA_DIR / name).read_text())

def _coerce_dates(obj):
    if isinstance(obj, dict):
        return {k: _coerce_dates(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_coerce_dates(v) for v in obj]
    if isinstance(obj, (datetime.date, datetime.datetime)):
        return obj.isoformat()
    return obj

def validate_design_md(metadata: dict) -> None:
    schema = _load_schema("design_md_schema.json")
    try:
        jsonschema.validate(_coerce_dates(metadata), schema)
    except jsonschema.ValidationError as e:
        raise ValidationError(f"design.md invalid: {e.message}") from e

def validate_plan_json(plan: dict, platform: str) -> None:
    schema_name = "plan_cpp_schema.json" if platform == "appstore" else "plan_csl_schema.json"
    schema = _load_schema(schema_name)
    try:
        jsonschema.validate(plan, schema)
    except jsonschema.ValidationError as e:
        field = e.path[-1] if e.path else "unknown"
        raise ValidationError(f"plan.json invalid at '{field}': {e.message}") from e
```

**Step 4: Run tests — verify they pass**

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/pytest tests/test_validate.py -v
```

Expected: `7 passed`

**Step 5: Commit**

```bash
cd ~/.claude/skills/cpp-csl-designer
git init && git add schemas/ scripts/validate.py tests/test_validate.py pyproject.toml
git commit -m "feat: add schemas + validate.py with tests"
```

---

## Task 4: Write build_prompts.py + Tests

**Files:**
- Create: `~/.claude/skills/cpp-csl-designer/scripts/build_prompts.py`
- Create: `~/.claude/skills/cpp-csl-designer/tests/test_build_prompts.py`
- Create: `~/.claude/skills/cpp-csl-designer/templates/prompts_cpp.md.j2`
- Create: `~/.claude/skills/cpp-csl-designer/templates/prompts_csl.md.j2`

**Step 1: Write failing tests**

File: `tests/test_build_prompts.py`

```python
import pytest
from scripts.build_prompts import build_prompts_md

DESIGN_META_CPP = {
    "app_name": "JuJuBit", "platform": "appstore",
    "design_direction": "毕业季", "primary_color": "#FF5A11",
    "accent_color": "#000000", "scene": "2A", "tone": "energetic",
    "target_audience": "Gen Z students",
}

DESIGN_META_CSL = {**DESIGN_META_CPP, "platform": "googleplay"}

CPP_PLAN = {
    "strategy": "2+1",
    "panorama": {
        "slot": [1, 2], "width": 2580, "height": 2796,
        "headline": "Graduate in Style", "scene": "2A",
        "gpt_prompt": "Wide panoramic graduation scene"
    },
    "feature_screen": {
        "slot": 3, "type": "feature_grid",
        "headline": "AI Does The Work", "gpt_prompt": "Feature grid screen"
    },
    "default_overlays": [{"slot": i, "headline": f"Feature {i}"} for i in range(4, 11)],
    "copy": {
        "promotional_text": "Graduation season is here.",
        "cpp_name": "JuJuBit - Grad Season"
    }
}

CSL_PLAN = {
    "strategy": "2+2",
    "feature_graphic": {
        "size": "1024x500", "headline": "Design Anything",
        "scene": "2A", "gpt_prompt": "Wide hero image"
    },
    "panorama": {
        "slot": [1, 2], "width": 2160, "height": 1920,
        "headline": "Create What You Love", "gpt_prompt": "Panoramic scene"
    },
    "feature_screens": [
        {"slot": 3, "type": "feature", "headline": "AI Magic", "gpt_prompt": "Feature screen"},
        {"slot": 4, "type": "benefit_cta", "headline": "Ship It Fast", "gpt_prompt": "CTA screen"},
    ],
    "default_overlays": [{"slot": i, "headline": f"Feature {i}"} for i in range(5, 9)],
    "copy": {
        "short_description": "AI custom collectibles. Describe it, we build it.",
        "full_description": "Long description here."
    }
}

def test_cpp_prompts_contains_panorama_section():
    md = build_prompts_md(DESIGN_META_CPP, CPP_PLAN)
    assert "Screen 01-02" in md
    assert "2580" in md
    assert "Graduate in Style" in md

def test_cpp_prompts_contains_crop_instruction():
    md = build_prompts_md(DESIGN_META_CPP, CPP_PLAN)
    assert "x=1290" in md

def test_cpp_prompts_contains_feature_screen():
    md = build_prompts_md(DESIGN_META_CPP, CPP_PLAN)
    assert "Screen 03" in md
    assert "AI Does The Work" in md

def test_cpp_prompts_contains_copy():
    md = build_prompts_md(DESIGN_META_CPP, CPP_PLAN)
    assert "Promotional Text" in md
    assert "Graduation season is here." in md

def test_csl_prompts_contains_feature_graphic():
    md = build_prompts_md(DESIGN_META_CSL, CSL_PLAN)
    assert "Feature Graphic" in md
    assert "1024" in md and "500" in md

def test_csl_prompts_contains_panorama():
    md = build_prompts_md(DESIGN_META_CSL, CSL_PLAN)
    assert "Screen 01-02" in md
    assert "2160" in md
    assert "x=1080" in md  # crop instruction

def test_csl_prompts_contains_both_feature_screens():
    md = build_prompts_md(DESIGN_META_CSL, CSL_PLAN)
    assert "Screen 03" in md
    assert "Screen 04" in md

def test_csl_prompts_contains_copy():
    md = build_prompts_md(DESIGN_META_CSL, CSL_PLAN)
    assert "Short Description" in md
    assert "AI custom collectibles" in md
```

**Step 2: Run tests — verify they fail**

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/pytest tests/test_build_prompts.py -v
```

Expected: `ModuleNotFoundError: No module named 'scripts.build_prompts'`

**Step 3: Write CPP Jinja2 template**

File: `templates/prompts_cpp.md.j2`

```jinja2
# CPP Prompts — {{ design.app_name }} · {{ design.design_direction }}
> Platform: App Store CPP · Strategy: 2+1 · Generated {{ now_str }}
> Design tokens: Primary {{ design.primary_color }} · Scene {{ design.scene }} · Tone {{ design.tone }}

---

## Screen 01-02 — Panorama（合并生成后裁切）

**生成规格：** {{ plan.panorama.width }}×{{ plan.panorama.height }}px 宽图（单次生成）
**字体规格：** Headline: Bebas Neue 140pt · Subtitle: Bebas Neue 52pt · Kicker: Outfit 36pt {{ design.primary_color }}
**安全区：** 顶部 180px / 底部 200px
**Scrim：** rgba(0,0,0,0.4) 线性，从底部 40% 向上渐变（禁径向）

**Headline（横跨两屏）：** {{ plan.panorama.headline }}

**GPT Image 2.0 Prompt：**
```
{{ plan.panorama.gpt_prompt }}

Art direction: Scene {{ plan.panorama.scene }}
{% if plan.panorama.scene == "2A" -%}
(2A: Warm cinematic film — graduation/gift. Warm amber tones, soft bokeh, emotional depth.)
{% elif plan.panorama.scene == "2B" -%}
(2B: Dark mythology — collectibles/DnD. Deep shadows, dramatic lighting, fantasy atmosphere.)
{% else -%}
(2C: Clean white utility — keycaps/3D. Pure white background, product-focused, precise.)
{% endif %}
Primary color accent: {{ design.primary_color }} (use sparingly as Kicker only, never as background)
Canvas: {{ plan.panorama.width }}×{{ plan.panorama.height }}px portrait
```

**裁切指令：** 从 x={{ plan.panorama.width // 2 }} 垂直切开
- 左半（x: 0 → {{ plan.panorama.width // 2 }}）→ Screen01.png
- 右半（x: {{ plan.panorama.width // 2 }} → {{ plan.panorama.width }}）→ Screen02.png

---

## Screen 03 — Feature（独立生成）

**规格：** 1290×2796px
**类型：** {{ plan.feature_screen.type }}
**Headline：** {{ plan.feature_screen.headline }}

**GPT Image 2.0 Prompt：**
```
{{ plan.feature_screen.gpt_prompt }}

Canvas: 1290×2796px portrait. Same visual language as Screen 01-02.
Primary color: {{ design.primary_color }}
```

---

## Screens 04-10 — Default Overlays（文案 overlay，使用真实 App 截图）

{% for overlay in plan.default_overlays -%}
### Screen {{ "%02d"|format(overlay.slot) }}
- Headline: **{{ overlay.headline }}**{% if overlay.sub %} · Sub: {{ overlay.sub }}{% endif %}

{% endfor %}

---

## Store Copy

**Promotional Text（≤170 chars，{{ plan.copy.promotional_text|length }}/170）：**
{{ plan.copy.promotional_text }}

**CPP Name（≤30 chars，{{ plan.copy.cpp_name|length }}/30）：**
{{ plan.copy.cpp_name }}
```

**Step 4: Write CSL Jinja2 template**

File: `templates/prompts_csl.md.j2`

```jinja2
# CSL Prompts — {{ design.app_name }} · {{ design.design_direction }}
> Platform: Google Play CSL · Strategy: 2+2 · Generated {{ now_str }}
> Design tokens: Primary {{ design.primary_color }} · Scene {{ design.scene }} · Tone {{ design.tone }}

---

## Feature Graphic（独立生成，横版）

**规格：** 1024×500px，PNG，≤1MB
**Headline：** {{ plan.feature_graphic.headline }}

**GPT Image 2.0 Prompt：**
```
{{ plan.feature_graphic.gpt_prompt }}

Canvas: 1024×500px landscape (horizontal). Full-bleed photography.
Bebas Neue ~90pt centered or left-aligned headline.
Scene {{ plan.feature_graphic.scene }}: {% if plan.feature_graphic.scene == "2A" %}warm cinematic film{% elif plan.feature_graphic.scene == "2B" %}dark mythology{% else %}clean white utility{% endif %}
Primary color accent: {{ design.primary_color }}
```

---

## Screen 01-02 — Panorama（合并生成后裁切）

**生成规格：** {{ plan.panorama.width }}×{{ plan.panorama.height }}px 宽图
**注意：** 禁止 iPhone 外框，全出血，全竖屏
**安全区：** 顶部 100px / 底部 150px
**Headline：** {{ plan.panorama.headline }}

**GPT Image 2.0 Prompt：**
```
{{ plan.panorama.gpt_prompt }}

Canvas: {{ plan.panorama.width }}×{{ plan.panorama.height }}px.
NO iPhone frame, NO device mockup. Full-bleed only.
Bebas Neue 140pt headline. scrim rgba(0,0,0,0.4) linear from bottom 40%.
Primary color: {{ design.primary_color }}
```

**裁切指令：** 从 x={{ plan.panorama.width // 2 }} 垂直切开
- 左半 → Screen01.png
- 右半 → Screen02.png

---

{% for screen in plan.feature_screens %}
## Screen {{ "%02d"|format(screen.slot) }} — {{ screen.type|replace("_", " ")|title }}（独立生成）

**规格：** 1080×1920px，无 iPhone 外框
**Headline：** {{ screen.headline }}

**GPT Image 2.0 Prompt：**
```
{{ screen.gpt_prompt }}

Canvas: 1080×1920px portrait. NO iPhone frame. Full-bleed or clean UI.
Same visual language as Feature Graphic. Primary color: {{ design.primary_color }}
```

{% endfor %}

---

## Screens 05-08 — Default Overlays

{% for overlay in plan.default_overlays -%}
### Screen {{ "%02d"|format(overlay.slot) }}
- Headline: **{{ overlay.headline }}**

{% endfor %}

---

## Store Copy

**Short Description（≤80 chars，{{ plan.copy.short_description|length }}/80）：**
{{ plan.copy.short_description }}

**Full Description（≤4000 chars，{{ plan.copy.full_description|length }}/4000）：**
{{ plan.copy.full_description }}
```

**Step 5: Write build_prompts.py**

```python
from datetime import datetime
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape

TEMPLATES = Path(__file__).parent.parent / "templates"

def build_prompts_md(design_meta: dict, plan: dict) -> str:
    platform = design_meta["platform"]
    template_name = "prompts_cpp.md.j2" if platform == "appstore" else "prompts_csl.md.j2"

    env = Environment(
        loader=FileSystemLoader(TEMPLATES),
        autoescape=select_autoescape(),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = env.get_template(template_name)
    return template.render(
        design=design_meta,
        plan=plan,
        now_str=datetime.now().strftime("%Y-%m-%d %H:%M"),
    )


if __name__ == "__main__":
    import argparse, json, sys
    import frontmatter
    from scripts.validate import validate_design_md, validate_plan_json

    p = argparse.ArgumentParser()
    p.add_argument("--design-md", required=True)
    p.add_argument("--plan-json", required=True)
    p.add_argument("--out", required=True)
    args = p.parse_args()

    design = frontmatter.load(args.design_md)
    plan = json.loads(Path(args.plan_json).read_text())

    validate_design_md(design.metadata)
    validate_plan_json(plan, design.metadata["platform"])

    md = build_prompts_md(design.metadata, plan)
    Path(args.out).write_text(md)
    print(f"✓ prompts.md → {args.out}", file=sys.stderr)
```

**Step 6: Run tests — verify they pass**

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/pytest tests/test_build_prompts.py -v
```

Expected: `8 passed`

**Step 7: Commit**

```bash
git add scripts/build_prompts.py templates/ tests/test_build_prompts.py
git commit -m "feat: add build_prompts.py + Jinja2 templates + tests"
```

---

## Task 5: Copy + Adapt Utility Scripts

**Files:**
- Create: `~/.claude/skills/cpp-csl-designer/scripts/import_pngs.py` (copy verbatim)
- Create: `~/.claude/skills/cpp-csl-designer/scripts/r2_upload.sh` (update path prefix)
- Create: `~/.claude/skills/cpp-csl-designer/scripts/lark_doc.sh` (copy verbatim)

**Step 1: Copy import_pngs.py verbatim**

```bash
cp ~/.claude/skills/appstore-aso-product-page-design/scripts/import_pngs.py \
   ~/.claude/skills/cpp-csl-designer/scripts/import_pngs.py
```

**Step 2: Write r2_upload.sh with updated path prefix**

The only change from the original: S3 path uses `jujubit/cpp-csl/` instead of `jujubit/cpp/`.

```bash
#!/usr/bin/env bash
# Usage: r2_upload.sh <local_file> <slug> <version> <filename>
set -euo pipefail

LOCAL_FILE="$1"
SLUG="$2"
VERSION="$3"
FILENAME="$4"

ENDPOINT="https://9208ec43eec425bdc78e507bb3819360.r2.cloudflarestorage.com"
BUCKET="openclaw-jeff-obsidian"
PUB_PREFIX="https://pub-3ffb17ad444640baae764bb0eb0d16c9.r2.dev"

S3_PATH="jujubit/cpp-csl/${SLUG}/${VERSION}/${FILENAME}"

aws s3 cp "$LOCAL_FILE" "s3://${BUCKET}/${S3_PATH}" \
  --profile r2-s3 \
  --endpoint-url "$ENDPOINT" \
  --acl public-read \
  >&2

echo "${PUB_PREFIX}/${S3_PATH}"
```

```bash
chmod +x ~/.claude/skills/cpp-csl-designer/scripts/r2_upload.sh
```

**Step 3: Copy lark_doc.sh verbatim**

```bash
cp ~/.claude/skills/appstore-aso-product-page-design/scripts/lark_doc.sh \
   ~/.claude/skills/cpp-csl-designer/scripts/lark_doc.sh
chmod +x ~/.claude/skills/cpp-csl-designer/scripts/lark_doc.sh
```

**Step 4: Verify import_pngs works**

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/python -c "from scripts.import_pngs import import_pngs; print('import_pngs ok')"
```

Expected: `import_pngs ok`

**Step 5: Commit**

```bash
git add scripts/import_pngs.py scripts/r2_upload.sh scripts/lark_doc.sh
git commit -m "feat: add utility scripts (import_pngs, r2_upload, lark_doc)"
```

---

## Task 6: Write References Documentation

**Files:**
- Create: `~/.claude/skills/cpp-csl-designer/references/design-spec-appstore.md`
- Create: `~/.claude/skills/cpp-csl-designer/references/design-spec-googleplay.md`
- Create: `~/.claude/skills/cpp-csl-designer/references/best-practices.md`

**Step 1: Write design-spec-appstore.md**

```markdown
# App Store CPP 设计规格

## 画布

| 设备 | 尺寸 | 用途 |
|------|------|------|
| iPhone 6.9" | 1290×2796px | 主要，必须 |
| iPad 13" | 2048×2732px | 可选 |

## 安全区
- 顶部：180px（状态栏 + 动态岛）
- 底部：200px（Home indicator）

## 排版（基准：1290px 宽）

| 元素 | 字号 | 字体 | 颜色 |
|------|------|------|------|
| Hero 标题 | 140pt | Bebas Neue | #FFFFFF（深底）/ #000000（浅底）|
| 副标题 | 52pt | Bebas Neue | 同上 |
| Kicker | 36pt | Outfit | #FF5A11（每张唯一一处）|
| 正文（极少用）| ≥22pt | Outfit | 同标题 |

## 对比度要求
- WCAG AA：正文 ≥4.5:1，大字 ≥3:1
- 禁止：正文放橙底（#FF5A11 对比度 3.12:1，不达标）
- Scrim：`rgba(0,0,0,0.4)` 线性，从底部 40% 向上（禁径向）

## Panorama 规格
- 生成宽图：2580×2796px
- 裁切：x=1290 垂直切开 → Screen01.png + Screen02.png
- 标题横跨两屏，布局需考虑裁切线

## 文字区域占比
- 文字区域 ≤ 40% 画布高度，其余留给视觉

## 截图数量限制
- 最多 10 张
- 策略：前 3 张 AI 生成（2 panorama + 1 feature），后 7 张默认截图

## 文案字符限制
- Promotional Text：≤170 chars（超出拒绝生成）
- CPP Name：≤30 chars（超出截断 + warning）
- Screenshot Headline：≤25 chars（warning）
```

**Step 2: Write design-spec-googleplay.md**

```markdown
# Google Play CSL 设计规格

## 资产清单

| 资产 | 规格 | 限制 |
|------|------|------|
| Feature Graphic | 1024×500px，PNG/JPEG | ≤1MB |
| 手机截图 | 1080×1920px（推荐）| 最多 8 张 |
| 平板截图 | 1200×1920px | 可选 |

## 安全区（手机截图）
- 顶部：100px
- 底部：150px

## 截图硬性禁止
- 禁止 iPhone 外框（必须用 Android 外框或无外框）
- 禁止展示价格（违反 Google Play 政策）
- 必须全竖屏（禁横屏截图）

## Panorama 规格
- 生成宽图：2160×1920px
- 裁切：x=1080 垂直切开 → Screen01.png + Screen02.png

## Feature Graphic 排版
- 字号：Bebas Neue ~90pt（1024px 宽基准）
- 构图：全出血横版，左对齐或居中标题
- 与截图保持同一场景/视觉语言

## 搜索结果可见截图
- 用户不滚动可见：前 4 张
- 策略：前 4 张全 AI 生成（2 panorama + 2 feature），后 4 张默认截图

## 文案字符限制
- Short Description：≤80 chars（超出拒绝生成，折叠前可见，最重要）
- Full Description：≤4000 chars（超出拒绝生成）
- Feature Graphic Headline：≤20 chars（warning）
```

**Step 3: Write best-practices.md**

```markdown
# CPP / CSL 设计最佳实践

## 竞品参考（实证）

### Perplexity（App Store + GP）
- 策略：2 panorama + 1 feature → 经典 2+1
- Screen 1："Ask anything. Do everything." — 全出血暗调人物，Headline 居左
- Screen 2：同一人物延续，副标题 "From health to travel..." 底部
- Screen 3："Find the best models in one place" — 浅色 UI 展示，完全换风格
- **关键洞察**：1-2 情绪驱动，3 信息驱动，风格切换创造节奏

### Claude（App Store + GP）
- 策略：2 panorama + 独立 feature screens
- Screen 1："The AI for problem solvers" — 暗调人物近景
- Screen 2："Keep thinking." — 同一人物，场景延续
- Screen 3：浅色 UI，"Talk to your desktop from your phone"
- **GP 实证**：GP 搜索结果中 panorama 接缝清晰可见，跨屏方案在 GP 完全成立

### CapCut（App Store）
- 策略：3 张独立，每张强调一个功能（Video & Photo Magic / AutoCut / AI Translator）
- 适合功能多样的工具类 App

## 2+1 策略（App Store CPP）

```
Screen 1-2: 情绪 + 品牌 → 建立场景认同
Screen 3:   功能 + 价值 → 转化意图
Screen 4-10: 产品截图 → 细节验证
```

## 2+2 策略（Google Play CSL）

```
Feature Graphic: 横版 Hero → 搜索结果最显眼位置
Screen 1-2: 情绪 + 品牌 → panorama
Screen 3:   核心功能展示
Screen 4:   利益点 / CTA
Screen 5-8: 产品截图
```

## Panorama 生成技巧
1. 先确定裁切线两侧的内容（左屏/右屏各承担什么）
2. Headline 可以：①完全在左屏；②横跨两屏（更有冲击力）
3. 背景图的主体（人物/产品）避免压在裁切线上
4. 生成后在 ChatGPT 预览时按照指定 x 值裁切

## 场景-受众对照（JuJuBit）
| 场景 | 视觉档 | 适合受众 | CPP 优先级 |
|------|--------|---------|-----------|
| 毕业季 / 礼物 | 2A 暖影电影 | Gift buyers | RICE 9.0（最高）|
| DnD / 收藏品 | 2B 暗黑神话 | Collectors / Gamers | 次优先 |
| 键帽 / 3D | 2C 白底实用 | Tech enthusiasts | 第三优先 |
```

**Step 4: Commit**

```bash
git add references/
git commit -m "docs: add design specs and best practices references"
```

---

## Task 7: Write SKILL.md（核心编排文件）

**Files:**
- Create: `~/.claude/skills/cpp-csl-designer/SKILL.md`

**Step 1: Write SKILL.md**

```markdown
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

**设计规范参考：**
- App Store：`references/design-spec-appstore.md`
- Google Play：`references/design-spec-googleplay.md`
- 竞品最佳实践：`references/best-practices.md`

**JuJuBit 品牌约束（每次必读）：**
- 主色 `#FF5A11`，字体 Bebas Neue（标题）+ Outfit（正文）
- 场景三档：2A 暖影电影 / 2B 暗黑神话 / 2C 白底实用
- Hero 标题 140pt / 副标题 52pt / Kicker 36pt（基于 1290px 宽）

---

## Step 1：选平台 + App 信息

用 AskUserQuestion 一次问：
- 平台（App Store CPP / Google Play CSL）
- App 信息（App Store ID / URL 或 GP 包名）

---

## Step 2：设计方向输入

用 AskUserQuestion 一次问：
- 设计方向（文字描述，如"毕业季"、"暗黑 DnD 主题"）
- 参考图路径（1-5 张，拖入路径，可空）
- 目标受众（可空）
- 品牌色是否有变（默认 #FF5A11，可空）

---

## Step 3：推断 design.md

根据设计方向 + 参考图（若有）推断：
- `scene`（2A/2B/2C，基于设计方向和参考图视觉色调）
- `tone`（energetic / mystical / clean）
- `font_style`（固定 bebas-neue+outfit）

生成 draft design.md，展示给用户确认。确认后落盘：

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

生成包含以下内容的 plan.json 草案：
- `panorama`：slot [1,2]，2580×2796，headline（≤30 chars），scene，gpt_prompt
- `feature_screen`：slot 3，type，headline（≤25 chars），gpt_prompt
- `default_overlays`：slot 4-10，每张 headline（≤25 chars）
- `copy.promotional_text`（≤170 chars）+ `copy.cpp_name`（≤30 chars）

### CSL（Google Play）— 策略 2+2

生成包含以下内容的 plan.json 草案：
- `feature_graphic`：1024×500，headline（≤20 chars），scene，gpt_prompt
- `panorama`：slot [1,2]，2160×1920，headline（≤30 chars），gpt_prompt
- `feature_screens`：slot 3（feature）+ slot 4（benefit_cta），各含 headline（≤25 chars）+ gpt_prompt
- `default_overlays`：slot 5-8，每张 headline（≤25 chars）
- `copy.short_description`（≤80 chars）+ `copy.full_description`（≤4000 chars）

展示完整 plan.json 草案给用户确认，可迭代修改。确认后落盘并校验：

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

生成 prompts.md：

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/python -m scripts.build_prompts \
  --design-md "<path>/design.md" \
  --plan-json "<path>/plan.json" \
  --out "<path>/prompts.md"
```

然后告知用户操作步骤：

> 1. 打开 ChatGPT，切换到 **GPT Image 2.0** 模型
> 2. 打开 `prompts.md`，按顺序操作：
>    - **Panorama**：直接粘贴 prompt，要求输出宽图（CPP: 2580×2796 / CSL: 2160×1920）
>    - 下载宽图，按裁切指令切成两张，分别命名 Screen01.png / Screen02.png
>    - **Feature Screen(s)**：各屏单独 prompt，下载命名 Screen03.png（+ Screen04.png for CSL）
>    - **Feature Graphic**（CSL only）：独立 prompt，下载命名 FeatureGraphic.png
> 3. 把所有 PNG 放入 `~/Downloads`，完成后告诉我「导好了」

---

## Step 6：接收图片 → R2 上传 → 飞书 review 文档

### 6a：Import PNGs

CPP 预期文件（3 张）：`Screen01.png Screen02.png Screen03.png`
CSL 预期文件（4 张 + Feature Graphic）：`Screen01.png Screen02.png Screen03.png Screen04.png FeatureGraphic.png`

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/python -c "
from scripts.import_pngs import import_pngs
from pathlib import Path
dst = Path('<path>/frames/v1')
# CPP
moved = import_pngs(Path.home()/'Downloads', dst, r'^Screen0[1-3]\.png$', 3)
# CSL
# moved = import_pngs(Path.home()/'Downloads', dst, r'^(Screen0[1-4]|FeatureGraphic)\.png$', 5)
for p in moved: print(p)
"
```

### 6b：R2 上传

```bash
SLUG="<slug>"
VER="v1"
for f in <path>/frames/v1/*.png; do
  bash ~/.claude/skills/cpp-csl-designer/scripts/r2_upload.sh \
    "$f" "$SLUG" "$VER" "$(basename $f)"
done
```

### 6c：生成飞书 review 文档

渲染 review.md（包含 R2 预览链接 + prompts + copy），创建飞书文档：

```bash
bash ~/.claude/skills/cpp-csl-designer/scripts/lark_doc.sh \
  create "【CPP/CSL】<App> - <设计方向> - <Date>" \
  "<path>/review.md"
```

把返回 URL 写入 `<path>/README.md`。

---

## 错误处理

- 文案超限：生成阶段硬校验（validate_plan_json），超出 promotional_text/short_description 拒绝生成
- R2/Lark 失败：3-strike 规则，连续 3 次失败 → BLOCKED
- 用户导入图片数量不符：MissingFiles 异常 → 提示用户检查 ~/Downloads

## 反馈循环（v2+）

1. 用户口述修改（"第 3 张文案改成 X"）
2. 改 plan.json / design.md → 版本号 v1 → v2
3. 重跑 build_prompts → 新 prompts.md
4. 用户在 ChatGPT 重新生图对应屏
5. import_pngs 到 frames/v2/，R2 上传
6. lark_doc.sh update 更新飞书文档
```

**Step 2: Verify SKILL.md is loadable by checking syntax**

```bash
cd ~/.claude/skills/cpp-csl-designer
python3 -c "
import re
content = open('SKILL.md').read()
assert '---' in content[:50], 'Missing frontmatter'
assert 'Step 1' in content, 'Missing steps'
assert 'Step 6' in content, 'Missing step 6'
print('✓ SKILL.md structure ok')
"
```

Expected: `✓ SKILL.md structure ok`

**Step 3: Commit**

```bash
git add SKILL.md
git commit -m "feat: add SKILL.md — main orchestration for cpp-csl-designer"
```

---

## Task 8: Write README.md

**Files:**
- Create: `~/.claude/skills/cpp-csl-designer/README.md`

**Step 1: Write README.md**

```markdown
# cpp-csl-designer

> Claude Code skill：设计方向 + 参考图 → App Store CPP（2+1）/ Google Play CSL（2+2）截图 prompt + 文案 → 飞书 review 文档。

## 安装

1. Skill 在 `~/.claude/skills/cpp-csl-designer/`，Claude Code 自动加载
2. Python 依赖：`cd ~/.claude/skills/cpp-csl-designer && .venv/bin/pip install -e ".[dev]"`
3. R2 配置：`~/.aws/credentials` 须有 `[r2-s3]` profile
4. lark-cli：`lark-cli auth login`

## 使用

在 Claude Code 里说：

```
帮我为 JuJuBit（毕业季主题）做一套 App Store CPP
帮我做 Google Play CSL，设计方向：暗黑 DnD
```

skill 引导 6 步流程，最终输出 prompts.md（用于 ChatGPT GPT Image 2.0 生图）+ 飞书 review 文档。

## 与 appstore-aso-product-page-design 的区别

| 维度 | cpp-csl-designer | appstore-aso-product-page-design |
|------|-----------------|----------------------------------|
| 平台 | App Store CPP + Google Play CSL | App Store CPP 只 |
| 截图策略 | 2+1（CPP）/ 2+2（CSL）| P1-P4 灵活模式 |
| 输入 | 设计方向文字 + 参考图 | App ID / 截图 |
| 生图数量 | CPP: 3张 / CSL: 4张 + Feature Graphic | 最多 10 张 |

## 测试

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/pytest tests/ -v
```

## 目录结构

```
.
├── SKILL.md             # 编排大脑
├── README.md
├── pyproject.toml
├── references/          # 设计规范 + 最佳实践
├── schemas/             # JSON Schema（design.md + plan CPP/CSL）
├── templates/           # Jinja2 模板
├── scripts/             # Python + bash 工具
└── tests/
```
```

**Step 2: Commit**

```bash
git add README.md
git commit -m "docs: add README.md"
```

---

## Task 9: Run Full Test Suite

**Step 1: Run all tests**

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/pytest tests/ -v --tb=short
```

Expected: All tests pass (≥15 tests across validate + build_prompts)

**Step 2: Smoke test CPP end-to-end**

```bash
cd ~/.claude/skills/cpp-csl-designer
mkdir -p /tmp/cpp-smoke-test

# Write a minimal design.md
cat > /tmp/cpp-smoke-test/design.md << 'EOF'
---
app_name: JuJuBit
platform: appstore
design_direction: 毕业季
primary_color: "#FF5A11"
accent_color: "#000000"
font_style: bebas-neue+outfit
tone: energetic
scene: 2A
target_audience: Gen Z students
---
EOF

# Write a minimal plan.json
python3 -c "
import json
plan = {
  'strategy': '2+1',
  'panorama': {'slot': [1,2], 'width': 2580, 'height': 2796,
               'headline': 'Graduate in Style', 'scene': '2A',
               'gpt_prompt': 'Wide graduation panoramic scene'},
  'feature_screen': {'slot': 3, 'type': 'feature_grid',
                     'headline': 'AI Does The Work',
                     'gpt_prompt': 'Feature grid showing AI capabilities'},
  'default_overlays': [{'slot': i, 'headline': f'Feature {i}'} for i in range(4,11)],
  'copy': {'promotional_text': 'Graduation season. Design yours.',
           'cpp_name': 'JuJuBit - Grad Season'}
}
json.dump(plan, open('/tmp/cpp-smoke-test/plan.json','w'), indent=2)
"

.venv/bin/python -m scripts.build_prompts \
  --design-md /tmp/cpp-smoke-test/design.md \
  --plan-json /tmp/cpp-smoke-test/plan.json \
  --out /tmp/cpp-smoke-test/prompts.md

echo "=== CPP prompts.md preview ===" && head -40 /tmp/cpp-smoke-test/prompts.md
```

Expected: prompts.md renders with panorama section, crop instruction, copy section

**Step 3: Smoke test CSL end-to-end**

```bash
cat > /tmp/csl-smoke-test.json << 'EOF'
{
  "strategy": "2+2",
  "feature_graphic": {"size": "1024x500", "headline": "Design Anything",
    "scene": "2A", "gpt_prompt": "Landscape hero graduation scene"},
  "panorama": {"slot": [1,2], "width": 2160, "height": 1920,
    "headline": "Create What You Love", "gpt_prompt": "Panoramic scene"},
  "feature_screens": [
    {"slot": 3, "type": "feature", "headline": "AI Magic", "gpt_prompt": "Feature screen"},
    {"slot": 4, "type": "benefit_cta", "headline": "Ship It Fast", "gpt_prompt": "CTA screen"}
  ],
  "default_overlays": [{"slot": 5, "headline": "Browse"}, {"slot": 6, "headline": "Customize"},
                        {"slot": 7, "headline": "Order"}, {"slot": 8, "headline": "Receive"}],
  "copy": {"short_description": "AI custom collectibles. Describe it, we build it.",
           "full_description": "JuJuBit turns your ideas into collectibles.\n\nStep 1: Describe it.\nStep 2: AI designs it.\nStep 3: We ship it."}
}
EOF

# Update design.md platform to googleplay
sed 's/appstore/googleplay/' /tmp/cpp-smoke-test/design.md > /tmp/csl-design.md

.venv/bin/python -m scripts.build_prompts \
  --design-md /tmp/csl-design.md \
  --plan-json /tmp/csl-smoke-test.json \
  --out /tmp/csl-prompts.md

echo "=== CSL prompts.md preview ===" && head -50 /tmp/csl-prompts.md
```

Expected: CSL prompts.md renders with Feature Graphic, Panorama (2160px, x=1080 crop), Screen 03 + Screen 04

**Step 4: Final commit**

```bash
cd ~/.claude/skills/cpp-csl-designer
git add .
git commit -m "chore: final smoke test verification complete"
```

---

## Delivery Checklist

- [ ] `~/.claude/skills/cpp-csl-designer/SKILL.md` — main orchestration, Claude loads this
- [ ] `schemas/design_md_schema.json` — shared design.md validation
- [ ] `schemas/plan_cpp_schema.json` — CPP 2+1 plan validation
- [ ] `schemas/plan_csl_schema.json` — CSL 2+2 plan validation
- [ ] `scripts/validate.py` + `tests/test_validate.py` — 7 tests pass
- [ ] `scripts/build_prompts.py` + `templates/prompts_cpp.md.j2` + `templates/prompts_csl.md.j2` + `tests/test_build_prompts.py` — 8 tests pass
- [ ] `scripts/import_pngs.py` — copied from existing skill
- [ ] `scripts/r2_upload.sh` — path prefix updated to `jujubit/cpp-csl/`
- [ ] `scripts/lark_doc.sh` — copied from existing skill
- [ ] `references/design-spec-appstore.md` + `design-spec-googleplay.md` + `best-practices.md`
- [ ] `README.md`
- [ ] All tests pass: `.venv/bin/pytest tests/ -v`
- [ ] CPP smoke test: prompts.md renders correctly
- [ ] CSL smoke test: prompts.md renders correctly
