<img src=".github/icon.png" alt="项目图标" width="96">

# cpp-csl-designer

Skill for App Store CPP and Google Play CSL production.

Current JuJuBit workflow:

```text
ad asset / campaign page
  -> run folder
  -> brief + copy + prompt + QA
  -> one cross-screen master
  -> cropped screenshots
  -> App Store / Play spacing preview
  -> submission and experiment records
```

Use cases:

```text
帮我为 JuJuBit 毕业季做一套 App Store CPP
把这张广告素材转成三屏跨屏 CPP
继续优化这个 CPP，只改手机界面
帮我裁切 CPP master 并输出三张 App Store 截图
帮我做 Google Play CSL，设计方向：暗黑 DnD
```

Important files:

```text
SKILL.md
references/codex-direct-generation.md
references/jujubit-cpp-csl-workflow.md
references/googleplay-csl-workflow.md
references/asset-manifest.md
references/postprocess.md
references/design-spec-appstore.md
references/design-spec-googleplay.md
references/best-practices.md
```

Postprocess commands:

```bash
# iOS CPP: accepted Codex direct base -> 4130x2796 master + three 1290x2796 screenshots + preview
bash scripts/cpp_postprocess.sh <base-or-master.png> <run-folder> vNNN

# iOS landscape CPP: accepted horizontal base -> 2688x1242 final + review preview
bash scripts/cpp_landscape_postprocess.sh <base-or-final.png> <run-folder> vNNN

# Android CSL: feature graphic / screenshot / two-screen panorama
bash scripts/csl_postprocess.sh feature <base.png> <run-folder> vNNN
bash scripts/csl_postprocess.sh screen <base.png> <run-folder> vNNN
bash scripts/csl_postprocess.sh panorama <base.png> <run-folder> vNNN
```

Legacy `plan.json` scripts remain available for older non-panorama flows, but JuJuBit CPP work should follow the document-first workflow in `SKILL.md`.
