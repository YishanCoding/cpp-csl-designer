# Google Play CSL Workflow

## Scope

Use this for Google Play Custom Store Listings and Android screenshot sets. CSL is not just "CPP with different dimensions"; it needs its own preflight, first-visible screenshot strategy, and Android UI proof.

## Folder Pattern

```text
experiments/
  googleplay-csl/
    CSL-YYYYMMDD-NNN-<slug>/
      README.md
      brief.yaml
      source/
      copy/
        csl-copy.yaml
      prompts/
        gpt-image-2-feature-graphic.md
        gpt-image-2-screens.md
      generated/
      qa/
        preflight-review.md
        v001-review.md
        v001-googleplay-preview.png
      play-console/
        submission-notes.md
      metrics/
        metrics-template.csv
```

## Required Assets

- Feature Graphic: final `1024x500`, PNG/JPEG, under Play Console size limits.
- Phone screenshots: final `1080x1920`, portrait, no iPhone frames.
- First-visible set: first 4 screenshots must explain the ad promise and product proof without scrolling.
- Android real UI: use `assets/app-ui/manifest.yaml` with `platform: android` when app proof is required.

## Preflight

Create `qa/preflight-review.md` before generation:

```markdown
# Google Play CSL Preflight

status: pass | fail
locale:

## Listing Plan
- Feature Graphic:
- Screenshot 1:
- Screenshot 2:
- Screenshot 3:
- Screenshot 4:

## Real App / Product Proof
- Which screenshot uses real Android UI or truthful product proof?
- Source of truth:

## Copy
- Short Description:
- Full Description:

## Policy Checks
- No iPhone frame: pass/fail
- No fake UI: pass/fail
- No price/free/ranking/best claims unless verified: pass/fail
- No Google Play badge or install CTA inside screenshots: pass/fail
- No third-party IP/style/brand risk: pass/fail
- No personal data: pass/fail
- Suitable for app content rating: pass/fail
- Claims match current production app: pass/fail

## Decision
- pass/fail
- Required fixes:
```

## Codex Direct Generation

Feature Graphic:

```text
Create a wide landscape store Feature Graphic for Google Play.
No final text unless explicitly requested; typography will be added locally.
No phone/iPhone frame unless using a real Android UI screenshot as an inset.
```

Screenshots:

```text
Create a portrait Android store screenshot visual base.
No iPhone frame.
Use Android-real UI only if supplied from the app UI manifest.
Leave clean space for local typography.
```

Two-screen panorama:

```text
Create a 2160x1920-style continuous Android screenshot panorama with two invisible zones.
No visible divider.
Left zone and right zone must each work as a standalone 1080x1920 screenshot.
```

## QA

Ready only when:

- Feature Graphic final is `1024x500`.
- Screenshots final are `1080x1920`.
- First 4 screenshots explain hook, proof, result, and next step.
- No iPhone frames.
- Real Android UI source is named when UI appears.
- Locale copy and screenshot copy match.
- Google Play submission notes record targeting, locale, and experiment hypothesis.

## Local Postprocess

Use:

```bash
# Feature Graphic
bash /Users/yishan/.agents/skills/cpp-csl-designer/scripts/csl_postprocess.sh \
  feature generated/vNNN-feature-base.png <run-folder> vNNN

# Two-screen panorama
bash /Users/yishan/.agents/skills/cpp-csl-designer/scripts/csl_postprocess.sh \
  panorama generated/vNNN-panorama-base.png <run-folder> vNNN

# Single screenshot
bash /Users/yishan/.agents/skills/cpp-csl-designer/scripts/csl_postprocess.sh \
  screen generated/vNNN-screen-base.png <run-folder> vNNN
```
