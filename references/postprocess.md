# Local Postprocess And Preview

## iOS CPP

Inputs:

- Accepted visual base or already normalized master.
- Optional local typography layer plan.

Outputs:

```text
generated/vNNN-master.png          4130x2796
generated/vNNN-CPP_01.png          1290x2796
generated/vNNN-CPP_02.png          1290x2796
generated/vNNN-CPP_03.png          1290x2796
qa/vNNN-appstore-spacing-preview.png
qa/vNNN-appstore-spacing-preview-1800.png
```

Run:

```bash
bash /Users/yishan/.agents/skills/cpp-csl-designer/scripts/cpp_postprocess.sh \
  <base-or-master.png> \
  <run-folder> \
  vNNN
```

The script normalizes by resizing to fill `4130x2796` and center-cropping. This is acceptable only after the base already passes visual composition QA. It must not be used to rescue a bad or low-resolution base.

## iOS Landscape CPP

Inputs:

- Accepted horizontal base or already finished landscape CPP image.
- Active App Store Connect screenshot group must be `iPhone 6.5" Display`.

Outputs:

```text
generated/vNNN-landscape-6.5.png          2688x1242
qa/vNNN-landscape-6.5-preview.png         1344x621
qa/vNNN-landscape-export.md               export record
```

Run:

```bash
bash /Users/yishan/.agents/skills/cpp-csl-designer/scripts/cpp_landscape_postprocess.sh \
  <base-or-final.png> \
  <run-folder> \
  vNNN
```

The script normalizes by resizing to fill `2688x1242` and center-cropping. Use it only after the horizontal CPP has already passed visual QA, real-UI proof checks, and App Store preflight. It must not be used to convert a weak poster into a valid CPP.

The landscape script records input size, pixel count, aspect-ratio delta, export scale factor, and warnings for low-resolution or heavy-upscale inputs in `qa/vNNN-landscape-export.md`.

These warnings do not replace visual QA. `export_pass` only means the final file is `2688x1242`; the image is upload-ready only after `qa/vNNN-status.yaml` records `visual_status: visual_pass`.

Promotional Text can be checked with:

```bash
python scripts/check_promo_text.py --text "Your Promotional Text"
```

## Typography Layer

Final store copy should be local typography, not GPT Image text.

Font requirements:

- Headline: `Bebas Neue 400`.
- Body/subline: `Outfit 400/500`.
- No silent fallback to Arial/Helvetica for final assets.

If the fonts are missing, either install them or mark the output as a draft.

## Spacing Preview

The App Store preview places the three final screenshots side by side with neutral visible gaps. The preview is not submitted; it is for visual review of cross-screen rhythm and gutter safety.

Review the preview for:

- panel-to-panel story continuity,
- important objects clipped near gaps,
- headline readability at thumbnail scale,
- accidental discontinuity that was not obvious in the full master.

## Android CSL

Final output sizes:

```text
Feature Graphic: 1024x500
Phone screenshots: 1080x1920
Optional two-screen panorama source: 2160x1920 -> two 1080x1920 screenshots
```

Feature Graphic and screenshot previews should be generated separately because Google Play surfaces them in different contexts.

Run:

```bash
# Feature Graphic -> 1024x500
bash /Users/yishan/.agents/skills/cpp-csl-designer/scripts/csl_postprocess.sh \
  feature <base.png> <run-folder> vNNN

# Single phone screenshot -> 1080x1920
bash /Users/yishan/.agents/skills/cpp-csl-designer/scripts/csl_postprocess.sh \
  screen <base.png> <run-folder> vNNN

# Two-screen panorama -> 2160x1920 + Screen01/02
bash /Users/yishan/.agents/skills/cpp-csl-designer/scripts/csl_postprocess.sh \
  panorama <base.png> <run-folder> vNNN
```
