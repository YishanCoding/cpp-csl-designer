# JuJuBit CPP / CSL Workflow

## User Requirements Distilled

The workflow must support these actual operating requirements:

- JuJuBit has Meta and Google ads running, but install conversion is below benchmark. The store page must continue the exact reason the user clicked the ad.
- iOS priority is CPP. Android uses CSL, but the method should share asset analysis, copy, QA, and experiment records.
- CPP images for the current direction are cross-screen screenshots: generate or receive one complete master image, then crop it into three screenshots.
- The agent must not treat the three panels as independent banners.
- The agent must preserve working visual direction and only change the requested region during iteration, especially for phone UI edits.
- The agent must record failures and constraints so the same mistake does not repeat.
- When the user provides ad reference images, the agent must use them as the primary visual source: preserve and expand the reference direction rather than inventing an unrelated concept.

## Project Folder Pattern

Use this structure inside the project when available:

```text
experiments/
  appstore-cpp/
    CPP-YYYYMMDD-NNN-<slug>/
      README.md
      brief.yaml
      source/
      tmp/
      copy/
        cpp-copy.yaml
      prompts/
        gpt-image-2-master.md
      generated/
        v001-master.png
        v001-CPP_01.png
        v001-CPP_02.png
        v001-CPP_03.png
      qa/
        v001-review.md
        v001-appstore-spacing-preview.png
      appstore-connect/
        submission-notes.md
      metrics/
        metrics-template.csv
```

Create a new run folder for a substantially new direction, such as moving from `graduation-special` to `graduation-gift-v002`. Do not overwrite earlier runs.

## Source Reference Fidelity

The ad reference image is not a loose mood board. It is the conversion source of truth. The CPP/CSL must make the user feel: "this is the same thing I clicked, now explained clearly in the store."

Before writing a master prompt, extract three lists:

```yaml
source_reference:
  preserve:
    - main subject and character type
    - product category and physical object
    - lighting direction and color mood
    - camera angle / table / background logic
    - key promise that caused the click
  extend:
    - add missing left/right scene space for the 3-screen master
    - turn ad composition into Hook -> Result -> Proof/Process
    - add product-proof details that are true to JuJuBit
    - add clean negative space for store-readable copy
  remove:
    - Download / install CTA
    - App Store or Google Play badge
    - third-party logos or competitor marks
    - unrelated JuJuBit logo inside screenshots unless explicitly requested
    - overclaiming text such as "generate in seconds" if the full promise is not instant
    - fake app UI
```

The generation prompt must say both:

- "Use the attached ad creative as the visual source. Preserve the core subject, mood, lighting, product type, and promise."
- "Expand the scene into a continuous wide panoramic App Store CPP master with three invisible composition zones. The final local delivery canvas will be `4130x2796`."

Do not use wording that implies a free original redesign, such as "create a new fantasy scene" without anchoring it to the reference. If the generated image no longer resembles the source asset's subject, mood, or promise, reject it even if it looks good.

### Reference Fidelity QA

Ask these before accepting a master:

- Would a user who clicked the ad recognize this as the same offer?
- Is the product subject still the same type of object as the source?
- Did we remove only ad-only clutter, not the core visual promise?
- Did the expansion add store clarity without replacing the source direction?
- Did the image avoid copying unsafe ad elements such as badges, CTA, or unrelated logos?

## App Store Review Preflight

For iOS CPP, preflight must happen before image generation. CPP is App Store metadata review, so the plan must be accurate for the currently live production app.

Full review rules reference (complete checklist with 2025-2026 updates):
`/Users/yishan/Library/Mobile Documents/com~apple~CloudDocs/works/Trippo/jujubit/知识库/appstore/38-AppStore-CPP审核要求完整指南.md`

Create `qa/preflight-review.md` for each run before generating images. Use:

```markdown
# App Store Review Preflight

status: pass | fail

## Screenshot Plan
- Screen 1:
- Screen 2:
- Screen 3:

## Required App Experience Proof
- Which screen shows real App UI, real product flow, or truthful current-version result proof?
- Source of truth for UI/proof:

## Metadata Accuracy
- Claims supported by current production app:
- Claims requiring removal:

## Forbidden Content Check
- Pure marketing poster only: pass/fail
- Fake UI: pass/fail
- App Store badge / Download CTA: pass/fail
- Price / ranking / best / free / limited-time claims: pass/fail
- Competitor or third-party IP marks (incl. unauthorized brand names): pass/fail
- Unmarked paid content / subscription / IAP: pass/fail
- AI feature overclaim (feature not in current production version): pass/fail
- Real user account info / profile / personal data visible in screenshots: pass/fail
- Violent, adult, or non-4+ screenshot content: pass/fail
- App Preview video (if submitted): pass/fail
  - Must be a real screen recording of the production app — no live action footage, no content from outside the app, no simulated or mocked screens
  - Must accurately represent current-version app UI and features

## Decision
- pass/fail
- Required fixes before generation:
```

### Preflight Pass Criteria

- At least one of the first three CPP screenshots must show or clearly prove real app experience:
  - real JuJuBit app UI screenshot,
  - real app flow such as describe -> preview -> customize,
  - truthful current-version product result proof tied to the app flow.
- The other screenshots may be emotional or product-photography led, but they must still support the same app/product promise.
- All visible claims must be true for the current production app.
- If a shown feature/result requires payment, subscription, or purchase, the plan must not imply it is free or included; screenshots showing paid features must note "subscription required" or equivalent (Guideline 2.3.2).
- Any account info, profile names, or UI data shown in screenshots must use fictional/demo data, not real user information (Guideline 2.3.9).
- Promotional Text must be <=170 characters and must not include prices, rankings, competitor names, unsupported claims, or time-sensitive fake urgency.
- AI feature descriptions in promotional text or screenshots must match current production app capabilities; do not describe features not yet live (Guideline 5.1.2(i), 2025-11).
- Deep link, if used, must point to a real reachable in-app destination. As of iOS 18, CPP deep links must be a registered Universal Link or URL scheme actively handled by the production app; a non-functional or unregistered deep link is a preflight fail.

### Automatic Preflight Fail

Fail and stop before image generation if:

- all three screenshots are pure ad posters, concept art, or non-app product renders with no app experience proof;
- the plan uses fake app UI or UI not based on JuJuBit's current app;
- the plan includes Download CTA, App Store badge, price, ranking, `#1`, `best`, `free`, `limited time`, competitor names, or third-party brands;
- the plan says `generate in seconds`, `artists perfect it`, `ships to your door`, or similar claims without current app/product evidence;
- the plan uses unlicensed IP style references such as Pixar, Funko Pop, Disney, LEGO, or official DnD branding;
- the plan includes unauthorized use of another developer's brand name, icon, or product name in screenshots (Guideline 4.1(c), 2025-11);
- the plan shows real user account information, real profile names, or personal data in screenshots without replacing with fictional data (Guideline 2.3.9);
- the promotional text describes an AI feature (`AI-powered`, `instant AI`, etc.) for a capability not available in the current production app (Guideline 5.1.2(i), 2025-11);
- the screenshot content would not be acceptable for a 4+ App Store audience;
- the screenshots use unrelated device frames, third-party mockup assets, or product images of hardware not shown in the actual app experience, without the product being the app's subject matter;
- the Promotional Text uses app ranking language such as "top", "#1 in category", "#1 app", "most popular", "best app", or similar ranking claims not currently verified by Apple's charts;
- the CPP targets children under 13 and the Promotional Text or screenshots include IAP/subscription upsells, social features, or ad-targeting language not compliant with Apple Kids category rules (Guideline 1.3).

## iOS CPP Canvas Contract

Default CPP size contract:

```text
single screenshot: 1290 x 2796
virtual gutter:    130 px
3-screen master:   4130 x 2796
crop starts:       0, 1420, 2840
```

With `codex-direct` GPT Image generation, `4130x2796` is the local delivery master, not a guaranteed native model output. Save the returned base as `generated/vNNN-ai-base.png`, record its actual dimensions, and accept it only if the visual composition already works as a three-zone panoramic master.

Recommended Codex direct base threshold:

```text
aspect ratio: close to 1.477
minimum width: 2500px
minimum total pixels: 4MP
must contain: left hook area + center proof area + right outcome area
must not contain: final baked text, visible dividers, unrelated panels, fake UI
```

Crop commands:

```bash
magick master.png -crop 1290x2796+0+0 CPP_01.png
magick master.png -crop 1290x2796+1420+0 CPP_02.png
magick master.png -crop 1290x2796+2840+0 CPP_03.png
```

If the input master is larger or generated by image tools at a different size, first normalize it to `4130x2796` with an explicit crop/resize decision and record that decision in QA.

Do not normalize a low-quality or low-resolution horizontal generation into `4130x2796` and call it a master. A valid master must already contain the intended three-panel composition, visual hierarchy, subject placement, and cross-screen scene logic. Resizing is only a finishing operation, not a design operation.

Preferred local command:

```bash
bash /Users/yishan/.agents/skills/cpp-csl-designer/scripts/cpp_postprocess.sh \
  generated/vNNN-ai-base.png \
  <run-folder> \
  vNNN
```

## Gutter Safety

Hard danger zones in master coordinates:

```text
first gutter:  x = 1290..1419
second gutter: x = 2710..2839
```

Recommended expanded danger zones:

```text
first expanded:  x = 1170..1540
second expanded: x = 2590..2960
```

Allowed in gutter zones:

- background texture
- table surface
- smoke, light, shadow
- non-essential decorative lines

Forbidden in gutter zones:

- face, hands, important character details
- product hero or figurine head/body
- phone screen, card, button, price, product title
- headline, subline, logo, step number
- any text that must be read

## Design Gates Learned From Failed Versions

Rejected `v002-master.png` pattern:

- Three panels had no single visual system.
- Panel 2 and Panel 3 app screenshots did not relate to Panel 1's subject.
- CPP image repeated JuJuBit logo unnecessarily.
- Background looked cluttered and collage-like.
- App UI was fake or not clearly JuJuBit.

Hard rules after that failure:

- Start with one full master concept before cropping.
- Use a coherent table, light, depth, and object world across all panels.
- Crop and gutter coordinates are invisible production notes, not visual design elements.
- Never draw panel boundaries, dividers, crop lines, seams, frames, or three separate cards in the master.
- Keep the same hero subject consistent through the master. A detail shot is allowed only when it is planned and does not make the third crop feel like a different image.
- Do not add JuJuBit logo by default.
- Do not force app UI into emotion-led CPPs.
- If app UI is required, use or match real JuJuBit UI.
- Keep backgrounds clean enough for thumbnail reading.
- Do not create a blank/dark/blurred base and add text boxes locally as a substitute for a real CPP design.
- Do not proceed to crop merely because the file can be resized to `4130x2796`.
- Text overlay is allowed only after the image itself passes visual QA.

## Real App UI Assets

If a CPP needs app experience proof, use the project `assets/app-ui/manifest.yaml` format described in `references/asset-manifest.md`.

Stop before generation when:

- the plan requires real app UI but no manifest or screenshot path exists;
- the manifest screenshot path is unreadable or still evicted from iCloud Drive;
- the UI screenshot is for the wrong platform or locale;
- the UI contains personal data that has not been replaced with demo data.

Do not invent JuJuBit UI to satisfy App Store proof requirements.

## Generation Gate

Before generating image pixels, write and check these decisions after preflight passes:

- CPP type: emotion-led, product-proof-led, or function-flow-led.
- Source fidelity: what must be preserved, extended, and removed from the user's reference image.
- Source promise: the exact ad click reason to preserve.
- Three-panel story: what each panel proves.
- Master scene: one table/background/light/object system across all panels.
- Whether app UI appears. If yes, which real JuJuBit screenshot/UI card is the source of truth.
- Which crop provides App Store review proof of real app experience or current-version product flow.
- Forbidden elements: logo, App Store badge, Download CTA, fake UI, third-party style, school-like branding.
- Safe placement plan: what goes into each panel safe x range.
- Generation backend: `codex-direct` unless the user explicitly supplies an API or external image workflow.
- Local finishing plan: `ai-base -> 4130x2796 master -> local typography -> CPP crops -> spacing preview`.

Only after these are explicit should image generation start.

After generation, inspect the complete master before cropping:

- If the master is mostly empty, blurred, unreadable, unrelated, or lacks one coherent scene, reject it.
- If the master does not visibly preserve and extend the supplied reference image, reject it.
- If the master shows visible crop/panel boundaries or looks like three separate images placed side by side, reject it.
- If the subject changes inconsistently between crops, such as full-body hero in one area and unrelated half-body hero in another, reject it.
- If text was expected but the prompt produced a no-text image without prior approval, reject or rerun with explicit copy placement.
- Final screenshot copy should be added locally after the visual master passes QA. Reject AI-baked final text unless the user explicitly accepts it as draft.
- If subjects are missing or tiny after normalization, reject it.
- If it looks like three independent banners, reject it.
- If it uses fake UI when real UI is required, reject it.
- If it only becomes readable after adding large local text boxes, reject it.

Rejected master outputs should stay in `generated/` only if useful for history, and the QA file must mark them `not usable`.

## JuJuBit Brand and Typography

Use the project design file when present:

`/Users/yishan/Library/Mobile Documents/com~apple~CloudDocs/works/Trippo/jujubit/项目方案/JuJuBit-项目灵魂文件/design.md`

Operating defaults:

- Headline: `Bebas Neue 400`.
- Body/UI/price: `Outfit 400/500`.
- Orange: `#FF5A11`, accent only.
- Avoid orange lines on orange/yellow backgrounds.
- Avoid full orange/yellow backgrounds unless the source asset demands it and QA explicitly accepts the tradeoff.
- Avoid Impact, Arial, Helvetica, or other fallback fonts in final export unless the user explicitly accepts a draft.

## Copy Rules

CPP screenshot copy is conversion copy, not SEO copy.

For each run:

- Screen 1: answer why the ad click happened.
- Screen 2: show product proof or transformation.
- Screen 3: show outcome, gift, keepsake, or next step.

Keep screenshot text short:

- Headline target: 2-5 words, usually under 25 characters.
- Subline target: 5-8 words, usually under 40 characters.
- Promotional Text: under 170 characters, 1-2 precise sentences.

Avoid:

- `Download now`
- App Store badges inside screenshots
- claims the app cannot prove
- keyword stuffing
- long-tail ASO phrases in large headlines

## Graduation CPP Pattern

The direction that worked best in iteration:

```text
Panel 1: photo / phone preview
Panel 2: gift box arrives
Panel 3: finished graduation figurine on the desk
```

Keep:

- warm desk/table scene
- coherent gift narrative
- refined typography and product-photo quality
- real-looking JuJuBit phone UI

Watch outs:

- The phone card should not fill the whole screen.
- A small portion of the next card may be visible below, matching the real app list ratio.
- The figurine can protrude from the card, but not excessively.
- If the user says not to modify the second card, lock it completely.
- Match phone UI product title and price when provided, for example:
  - `Classic Realism - Sacramento Scholar`
  - `$47.99`

Avoid:

- `Jujubit College` or any school-like fake branding.
- school logos, mascots, or implied official school affiliation.
- Pixar, Funko Pop, Disney, LEGO, or similar style references.
- low-detail figurine output.

## Dark Fantasy / Tabletop CPP Pattern

Use for TRPG, DnD-like, fantasy miniature, dark character, or tabletop roleplaying ad assets.

Prefer:

- preserve the supplied ad's exact hero type first: solo hooded character, party of miniatures, warrior gift shot, etc.
- one continuous product photography scene
- a character/miniature as the hero
- controlled smoke, table, warm/cool contrast, and orange accent
- copy around custom character, tabletop RPG, fantasy miniature, gift, or collectible

Avoid:

- unrelated app screenshots
- fake UI
- repeated app logo
- fragmented panels that feel like unrelated banners
- pure fantasy poster triptychs with no app experience proof

For the two premium Feishu/Shennuo references:

- `Your DND Character` source: preserve the solo dark hooded/scythe character, black glossy material, stone base, gray studio/tabletop mood. Extend into a cleaner three-screen product-photography master. Remove JuJuBit logo, Download CTA, App Store badge, and any app install language.
- `What if your idea became real?` source: preserve the tabletop party-miniature promise, multiple fantasy figures, gaming table depth, and idea-to-miniature narrative. Extend into Hook -> party result -> finished tabletop/gift proof. Remove JuJuBit logo, Download CTA, App Store badge, and "generate in seconds" overclaim.

For `Your DND Character`, do not convert the right crop into a separate half-body portrait. Keep the same full-body hooded scythe miniature as the consistent hero; if using a close detail, make it secondary and clearly part of the same tabletop scene.

For App Store review safety, these dark fantasy CPPs should include at least one credible JuJuBit app/product-flow proof crop. Acceptable patterns:

- Screen 1: reference-faithful ad hook / character mood.
- Screen 2: real JuJuBit app UI or accurate UI-derived flow showing describe/preview/customize.
- Screen 3: finished miniature/product result that matches the same character or party.

If no real UI/proof source is available, stop at prompt/spec and ask for an app screenshot or product-flow proof before generating final CPP images.

## Local Iteration Protocol

When improving an existing generated image:

1. Identify the accepted base image.
2. State exactly what is locked.
3. State exactly what region can change.
4. Ask image generation/editing to change only that region.
5. After output, compare against locked elements.

Examples:

- "Only change the phone UI."
- "Only adjust the first product card."
- "Do not modify the second card."
- "Keep desk, box, figurine, headlines, and panel composition unchanged."

If a supposedly locked region changes, reject that version and re-run with stricter lock wording.

## QA Checklist

A version is not ready until these pass:

- Master exists and is the expected size.
- Three cropped screenshots exist and are `1290x2796`.
- Spacing preview exists.
- Screens read as one continuous design, not three unrelated banners.
- Text is readable at App Store thumbnail size.
- Gutter zones do not cut important content.
- Real app UI is used or accurately matched when UI appears.
- No JuJuBit logo unless intentionally required.
- No third-party IP/style risk.
- No school-like fake branding for graduation.
- Promotional text matches the ad promise and real product capability.
- Run docs record status and known issues.

## CPP Review States and Lock Behavior

Once a CPP is submitted for review, its content is locked. Know which actions are and are not available per state:

| State | Can Edit? | Can Add Localization? | Can Delete? | Can Withdraw? |
|---|---|---|---|---|
| Draft | Yes | Yes | Yes | N/A |
| Waiting for Review | No | No | No | Yes (withdraw resets to Draft) |
| In Review | No | No | No | Yes |
| Approved | No | No | Yes | N/A |
| Rejected | Yes (edit and resubmit) | Yes | Yes | N/A |

**"In Review" protocol:**
- Do not generate new versions or attempt to overwrite content while any CPP is "In Review." The submission is locked.
- If a critical error is found after submission but before approval, Withdraw is the only option. Withdrawal resets the CPP to Draft and requires re-submission, restarting the review queue.
- Never tell the user they can "just update" a CPP while it is In Review or Waiting for Review. They cannot.

**Parallel submission note:**
- A CPP can be submitted for review independently of an app binary update. If both are submitted simultaneously, Apple reviews them in parallel — CPP may approve or reject before the app update does.
- App update approval does NOT automatically approve a pending CPP. They are separate review items.

## Unresolved Items and Partial Rejection Handling

Apple may reject only some localizations or assets within a CPP submission, leaving others approved. This is a partial rejection.

**When a partial rejection occurs:**

1. Identify exactly which localization(s) or asset(s) were rejected. App Store Connect shows rejection reasons per item.
2. **Option A — Remove the rejected item:** Delete the rejected localization or screenshot set. The remaining approved content stays live. Use this when the rejected item is not critical.
3. **Option B — Edit and resubmit:** Correct the rejected item and resubmit the entire CPP. Note: each rejected item gets **only one edit attempt** per submission cycle. If the corrected version is rejected again, the item must be removed before the rest of the CPP can go live.
4. Do not resubmit without first confirming the root cause from the rejection reason. Apple's rejection notes are the authoritative source — do not guess.

**Workflow rule:**
- When a partial rejection is received, stop all new CPP generation work for that page until the rejection is resolved.
- Document the rejection reason and chosen resolution path (remove or edit) in `appstore-connect/submission-notes.md`.
- If the rejected item involved an AI feature claim or a third-party brand name, review all other CPPs for the same app for the same violation before resubmitting.

## Completion Output

Report:

- run folder path
- master path
- cropped screenshot paths
- spacing preview path
- QA status
- remaining blockers, if any

If operating under Connor project rules, also write a local `.connor-output/T{NNN}-result.md` with the conclusion and verification evidence.
