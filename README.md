# cpp-csl-designer

> Claude Code skill：设计方向 + 参考图 → App Store CPP（2+1）/ Google Play CSL（2+2）截图 prompt + 文案 → 飞书 review 文档。

## 安装

1. Skill 在 `~/.claude/skills/cpp-csl-designer/`，Claude Code 自动加载
2. Python 依赖：`cd ~/.claude/skills/cpp-csl-designer && .venv/bin/pip install -e '.[dev]'`
3. R2：`~/.aws/credentials` 须有 `[r2-s3]` profile
4. lark-cli：`lark-cli auth login`

## 使用

```
帮我为 JuJuBit（毕业季主题）做一套 App Store CPP
帮我做 Google Play CSL，设计方向：暗黑 DnD
```

## 测试

```bash
cd ~/.claude/skills/cpp-csl-designer
.venv/bin/pytest tests/ -v
```

## 目录结构

```
.
├── SKILL.md             # 编排大脑
├── references/          # 设计规范 + 竞品最佳实践
├── schemas/             # JSON Schema（design.md + plan CPP/CSL）
├── templates/           # Jinja2 模板（prompts_cpp / prompts_csl）
├── scripts/             # Python + bash 工具
└── tests/
```
