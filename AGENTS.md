# cpp-csl-designer

## 负责什么
- App Store CPP 和 Google Play CSL 素材制作的 skill。流程见 `README.md`、`SKILL.md`。

## 不归这里
- 本仓是历史镜像，日常维护在维护者的另一处主仓库；改动前先确认是否应该改这里。
- 具体项目的素材和投放数据不入库。

## 真源
- `SKILL.md`、`references/`、`schemas/`、`templates/`、`scripts/`。

## 怎么推进
- 所有改动走 PR，不直接推 `main`。
- PR 里写改了什么、为什么、怎么验证的；有 issue 就带上编号。
- 本仓公开：不写内部信息。

## 验证与上线
- `python3 -m pytest -q`（2026-12-29 跑过：18 个通过）。
- 没有 CI，合并不触发部署。有的机器直接把本仓克隆当 skill 用，拉取后即生效。
