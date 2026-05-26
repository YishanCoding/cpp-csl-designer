---
name: cpp-csl-designer
description: Use when designing, reviewing, or producing App Store CPP (Custom Product Pages) or Google Play CSL (Custom Store Listings), especially JuJuBit ad-to-store conversion workflows. Handles ad asset analysis, CPP/CSL run folders, brief/copy/prompt/QA docs, GPT Image generation direction, single-master cross-screen screenshots, crop output, App Store spacing preview, and submission/experiment records. Triggers for "做CPP", "做CSL", "商店截图设计", "优化商店转化率", "广告素材转CPP", "跨屏截图", "裁切CPP", "毕业季CPP", "Google Play CSL设计".
---

# cpp-csl-designer

## Purpose

Turn one ad asset or campaign theme into a reviewable store-listing experiment:

```
ad asset / campaign page
  -> run folder
  -> brief + copy + prompt + QA
  -> one master image
  -> cropped CPP/CSL screenshots
  -> spacing preview
  -> submission and metric records
```

For JuJuBit CPP work, always prefer the newer single-master workflow from `references/jujubit-cpp-csl-workflow.md`. The older 2+1 / 2+2 prompt builder is only a fallback for non-panorama store screenshots.

For JuJuBit single-image landscape CPP work, use `references/jujubit-landscape-cpp-workflow.md`. This is a separate workflow from the 3-screen panoramic CPP flow.

Default generation backend is `codex-direct`: the user asks Codex to generate the image in the current conversation. Codex direct generation does not guarantee exact pixel dimensions, so `4130x2796` is the final local delivery canvas for iOS CPP, not a required native GPT Image output size.

## Core Rules

- Run App Store review preflight before image generation for every iOS CPP. If preflight fails, stop and output fixes; do not generate images.
- Treat the user's ad reference image as the source of truth for the CPP/CSL direction. Preserve and extend its subject, mood, lighting, product promise, and composition logic; do not create an unrelated original concept.
- For JuJuBit physical-miniature CPPs, the featured product must be manufacturable as a 3D printed/painted miniature. Do not show disconnected floating magic effects, unsupported floating props, transparent glass/ice bodies, translucent limbs, or impossibly thin unsupported structures as part of the printed product.
- Before prompting image generation, explicitly classify source-image elements into `preserve`, `extend`, and `remove`. The prompt must include all three lists.
- Do not create three independent CPP images when the request is for cross-screen CPP. Create or receive one continuous master, then crop screenshots from it.
- Do not force a landscape single-image CPP into the 3-screen panoramic workflow. Treat single-image landscape CPP as its own output class with its own safe zones, QA checks, and export sizes.
- For iOS CPP, use the App Store 6.9" portrait screenshot size unless the user provides a different App Store Connect device group: `1290x2796` per screenshot.
- For a 3-screen iOS CPP master, use `4130x2796`: three `1290px` panels plus two `130px` virtual gutters.
- With `codex-direct`, first generate or receive a visually valid panoramic base image, save it as `generated/vNNN-ai-base.png`, record its actual dimensions with `identify`, then normalize locally to `4130x2796`. Reject low-resolution, wrong-ratio, or non-panorama bases instead of stretching them.
- Crop starts are fixed: `x=0`, `x=1420`, `x=2840`. Final screenshots must be exactly `1290x2796`.
- Crop/gutter coordinates are production constraints only. Do not let the image model draw visible panel boundaries, seams, dividers, frames, crop lines, or three separate cards inside the master.
- A cross-screen master must preserve one consistent subject system across the whole image. Do not show a full-body hero in one area and an unrelated half-body/detail subject in another unless the user explicitly asked for a detail panel.
- Screenshot copy must be applied in a controlled local typography layer unless the user explicitly asks for AI-baked draft text. GPT Image text is not accepted as final App Store / Play typography.
- Do not upscale a low-resolution horizontal AI image into `4130x2796` and treat it as a valid master. A base is acceptable only if it already has the intended three-zone composition and enough resolution for local finishing.
- Do not use local text overlay to rescue a bad master. Text overlay is acceptable only after the full visual master already passes composition QA.
- For JuJuBit landscape CPP, do not use local collage, rectangular pasted source crops, black masks, hard alpha cutouts, or flattened sample-image patching as a substitute for a coherent native redraw. If the available tool cannot produce one integrated tabletop scene, stop at prompt/spec and mark image generation blocked.
- For JuJuBit landscape CPP final assets, the accepted visual base must come from native image generation or image-to-image redraw that creates the tabletop scene, hero miniature, and phone proof together. Workers/local scripts may prepare prompts, docs, QA, and deterministic postprocess, but must not self-certify locally composited images as final upload assets.
- If final typography requires `Bebas Neue` or `Outfit` and those fonts are missing locally, stop or mark the output as draft. Do not silently substitute Arial/Helvetica for final assets.
- Keep faces, product hero, app UI, text, logo, buttons, prices, and important props out of gutter danger zones.
- Output the complete master, the cropped screenshots, and an App Store spacing preview before calling a version ready.
- Do not overwrite an existing run folder when the user asks for a new version. Create a new run with the next sequence number or explicit suffix.
- Limit each visual direction to three generation attempts. After three rejected bases or edits for the same issue, write a blocker note in `qa/vNNN-review.md` and stop.
- If a workflow requires real JuJuBit UI, load it from a project `assets/app-ui/manifest.yaml` or a user-provided screenshot path. If neither exists, stop at prompt/spec and ask for real UI assets.
- For JuJuBit landscape CPP final candidates, write `qa/vNNN-status.yaml` and validate it against `schemas/landscape_status_schema.json` before copying any image to the top-level upload filename.
- For JuJuBit landscape CPP, the top-level upload PNG may be copied only when `visual_status: visual_pass` and `export_status: export_pass` are both true. Dimension-only success is never enough.
- If AI-baked headline/subtitle text is used, run an OCR/manual text gate and record it under `ocr_text_gate`. Any misspelled headline or missing card text is a visual failure even if the image looks strong.
- Validate Promotional Text length with `scripts/check_promo_text.py` or an equivalent exact character count before writing copy docs or status files.
- When the user explicitly says the working App Store Connect group is `iPhone 6.5" Display`, export landscape finals only at `2688x1242`. Do not mix `2778x1284` into that set.

## JuJuBit Design Gate

Before generating or accepting a visual version, check the project design source if available:

`<project-root>/design.md`
<!-- project-root is the JuJuBit project soul file directory; configure this path for your local setup -->

Default JuJuBit constraints:

- Headline font: `Bebas Neue 400`.
- Body, labels, prices, and UI text: `Outfit 400/500`.
- Primary orange: `#FF5A11`, used as a small accent only, not a full background.
- Avoid rounded-card marketing clutter unless it is part of the real app UI.
- No fake app UI. If showing the app, use the user's provided real app screenshots or reproduce the real UI proportions carefully.
- iOS CPP screenshots cannot be pure marketing posters. At least one of the first three screenshots must show real App experience, real UI, real product flow, or a truthful current-version result proof.
- CPP screenshots normally do not need the JuJuBit logo because App Store already shows app icon/name.
- Avoid third-party style or trademark risk: no Pixar, Funko Pop, Disney, LEGO, school logos, mascots, or school-like fake branding.

## JuJuBit Landscape CPP Workflow

Use this branch when the user asks for one horizontal CPP screenshot generated from an ad asset, instead of a 3-screen continuous portrait master.

### Output class

- One final horizontal screenshot, not a panoramic source for later slicing.
- Primary target for JuJuBit current workflow: `iPhone 6.5" Display`, final export `2688x1242`.
- If the user explicitly works in another App Store Connect size group, match that group's exact horizontal requirement. Do not assume cross-compatibility between `2688x1242` and `2778x1284`.

### Input requirements

- One source ad image that defines the campaign hook, product fantasy, lighting, and composition mood.
- If app UI appears in the screenshot, one real JuJuBit app screenshot that becomes the UI source of truth.
- The intended store promise and headline text.

### Layout model

- This is a 3-zone horizontal composition, not a collage:
  - left copy-safe zone
  - center hero miniature zone
  - right app-proof zone
- Default safe planning for `2688x1242`:
  - copy-safe zone: `x=96..980`
  - hero zone: `x=820..2100`
  - app-proof zone: `x=1900..2592`
  - outer safety margin: `x=96..2592`, `y=80..1162`
- Treat `x=820..1020` and `x=1900..2100` as soft-overlap bands: background only, no faces, no phone UI, no critical text.

### Scene rules

- Preserve the ad's subject system, tabletop world, lighting direction, and emotional promise. Extend it into a truthful app screenshot, do not replace it with a generic poster.
- The phone must feel physically present in the same scene: perspective, reflections, black point, warmth, and contrast should match the tabletop environment.
- The app screenshot must not look pasted in. Add integrated lighting/reflection cues, but do not distort the real UI layout.
- If the phone UI is shown, keep the unchanged regions locked: status bar, top-left avatar logo, create button, tabs, lower cards, and overall phone size/angle unless the user asks to change them.
- If the user asks to change only one card, modify only that card's contents.
- If the horizontal hero scene shows one featured miniature outside the phone, that featured miniature must match the first-card subject shown inside the phone UI. Do not let the outer tabletop hero and the in-phone first card drift to different characters or model concepts.
- For multi-subject outer scenes such as an adventuring party, the phone first card should usually feature the most conversion-important hero miniature or a tight primary-group crop, not every outside subject. The outer scene can show the full group; the phone card should stay readable and product-focused.
- The selected phone-card subject must be visibly present in the outer scene and match that exact outer-scene character's silhouette, pose language, arm/hand posture, left/right hand roles, visible hand anatomy, hand count, weapon/prop grip, armor/clothing, base style, and color palette.
- Before generation, define the primary subject's hand/prop contract in the prompt, for example: `right hand holds staff downward, left hand relaxed open at side, both hands visible, no extra fingers, no alternate grip`. The phone first-card subject must reuse that contract instead of inventing a simplified or alternate pose.
- For every landscape CPP that shows the same product outside and inside the phone, write a `Subject Reproduction Contract` before generation. It must identify the primary subject and lock: head/helmet/hair silhouette, torso armor/clothing, left arm role, right arm role, exact weapon/prop type, exact weapon/prop contact point, hand gesture, base shape/details, and dominant colors. The prompt must say that the phone first-card is a scaled in-app product proof of this same contract, not a second character design.
- Avoid relying on vague phrases like `same subject`, `same character`, or `matching miniature` alone. They are insufficient because image models may redraw a similar variant. Use explicit local constraints such as `right hand grips the middle of the staff shaft, not the staff head`, `shield remains on left forearm`, `sword remains in right hand with blade angled down-left`, or `bow remains in left hand with right hand near string`.
- If the outer scene has multiple similar characters, explicitly identify the primary representative before generation. The phone first card must show that same representative, not a similar alternate variant.

### JuJuBit real-UI lock rules

- Use the user-provided JuJuBit screenshot as the UI source of truth.
- Keep logo shape, header structure, category chips, and card height consistent with the real app screenshot.
- Do not invent a new JuJuBit logo variant.
- Do not drift the top-left avatar icon from the default app screenshot.
- Keep phone header chip/icon labels clean and believable. Reject warped, melted, misspelled, duplicated, or unreadable chip/icon text. If tiny icon labels cannot render reliably, simplify to clean text-only chips while preserving the real layout rhythm.
- Header chips and category icons should match the real JuJuBit screenshot style as closely as possible: orange outlined `Foryou` chip with small colorful icon, pale `JuJuMon` chip with blue creature icon, `Pop` chip with small avatar icon, and `Fantasy` chip with dark fantasy icon. If exact icons cannot render cleanly, use simplified same-color-family icons rather than noisy off-brand symbols.
- If tab-row icons become soft or unclear at screenshot scale, remove them and keep text-only tabs.
- Do not change the phone size, angle, or placement between iterations unless the user asks.
- Do not change card height just to fit a new subject.
- Preserve the first-card image area's product grid when the real UI/reference card uses a grid. Missing horizontal/vertical grid lines are a reject condition, especially for JuJuBit first-card proof.
- Preserve the real first-card geometry: the visible first card should keep the same height/proportion as the source UI and show its lower rounded edge plus a small hint of the next card below when the reference screenshot does. Do not stretch the first card to fill the entire phone screen.
- Keep the first-card hero large, dominant, and conversion-focused relative to the card. Do not let it collapse into a small thumbnail.
- The first-card hero must remain a full-body product image: head, torso, legs, weapon/prop when relevant, and base should all be visible. Do not crop it into a close-up portrait, head-and-shoulders image, or torso-only image.
- Aim for the full-body first-card hero to occupy roughly 92-98% of the card image area's height for character-led CPPs while keeping the full silhouette and base visible. Only parts already present in the outer-scene subject's original silhouette may slightly overflow above the card image boundary for depth.
- The first-card hero must read as a 3D miniature, not a flat sticker: preserve contact shadows, base shadow, depth lighting, and subtle foreground overlap. The subject may slightly exceed the top edge of the card image area only; it must never exceed the left or right edges of the card image area.
- The first-card hero should have controlled app-card depth only at the top edge of the first-card image area. This top overflow must come from an existing silhouette element already visible on the outer hero, such as existing hair, shoulder, helmet, or existing weapon tip. Do not add a new crown, horn, feather, tiara, plume, ice spike, halo, flame, sparkle, animal ear, headpiece, or extra ornament just to create overflow. The model must never extend outside the phone screen/body or cover the app header, chips, product text, `Customize`, or `Buy Now`.
- Preserve readable first-card product text below the image area: concise product title plus one short descriptor line. Do not leave the first card image-only unless the real UI reference is image-only.
- Preserve the bottom CTA row when it exists in the source card layout. `Customize` and `Buy Now` must remain visible and legible.
- A first-card hero may slightly break above the card image area only if the reference app screenshot already does that. Keep the overflow subtle.
- Keep subject identity consistent across layers: the first-card hero inside the phone must depict the same miniature / character concept as the featured outer scene hero when both are present.
- Top-edge overflow is subordinate to subject consistency. If the outer subject has no suitable existing silhouette element for overflow, keep the subject fully inside the card rather than inventing new head decorations or props.
- In a party/group CPP, choose one primary representative character for the phone first card unless the user explicitly asks for a group card. The card subject should still clearly belong to the outer party concept, but readability and product-proof strength take priority over showing every party member.

### Copy rules

- If the user accepts AI-baked text, restrict the image to short, high-confidence English copy only.
- AI-baked headline/subtitle text is allowed only with a recorded text gate. Preferred stable path for unattended batches is local headline/subtitle typography after the visual scene passes composition QA.
- Do not reuse the same headline, subtitle, and promotional text across a CPP batch unless the user explicitly asks for a control group.
- App Store Connect Promotional Text must be 170 characters or fewer. Count characters before writing copy docs or `宣传文本.md`; if user-supplied text is longer, write a shortened compliant version and record the edit.
- Each screenshot should express the specific source material's click reason, character archetype, and audience intent.
- Use generic template copy such as `YOUR CHARACTER / MADE REAL` as a reference pattern, not as the default for every asset. Direction-specific examples include `FORGE YOUR KNIGHT`, `CREATE YOUR VILLAIN`, `DESIGN YOUR HEROINE`, `YOUR OC AS A MINIATURE`, `FORGE YOUR DARK HERO`, and `GIFT A CUSTOM HERO`.
- Do not use App Store badge, `Download`, `Free`, `#1`, ranking claims, price promotion claims, or false urgency in the landscape CPP hero image.
- Avoid button-style marketing CTA outside the real app UI.
- Recommended short-copy pattern:
  - `YOUR CHARACTER`
  - `MADE REAL`
  - `Customize a fantasy miniature`
  - `Made and shipped to your door`

### Brand accent and depth rules

- Preserve the small orange accent bar above the left headline when it supports the JuJuBit landscape template.
- If headline text overlaps the hero subject, allow selected foreground elements such as bows, weapon tips, horns, or capes to come in front of the text for controlled depth.
- Keep the headline readable. Do not let foreground overlap destroy full words.

### Review-proof rule

- A horizontal CPP cannot be just a poster. It must show real app experience, current UI, real product flow, or a truthful current-version result.
- If the output lacks that proof, fail preflight even if the art looks strong.

### Export rules

- For current JuJuBit 6.5" workflow, the only acceptable horizontal final is `2688x1242`.
- If the AI base is not already compliant, crop proportionally to the App Store aspect ratio and export a clean final at `2688x1242`.
- Use `bash scripts/cpp_landscape_postprocess.sh <base-or-final.png> <run-folder> vNNN` for deterministic local export and preview.
- Do not mix `2688x1242` and `2778x1284` in one 6.5" screenshot set.

### Reject conditions for landscape CPP

- Reject if the final image is not exactly the target App Store Connect size for the active screenshot group.
- Reject if Promotional Text exceeds 170 characters.
- Reject if the result depends on local collage artifacts: pasted rectangular crops, black cover blocks, hard masks, mismatched lighting, source borders, old ad text, App Store badges, old sample character remnants, old phone-card remnants, or previous-version text shadows.
- Reject if the final candidate was produced only by local drawing/compositing/template patching rather than native image generation or image-to-image redraw.
- Reject if the phone UI looks composited or pasted rather than scene-integrated.
- Reject if phone screen color, brightness, white point, saturation, shadow, or reflections do not match the surrounding tabletop scene. A clean bright app screenshot that looks pasted over a dark/cool/warm scene is not acceptable.
- Reject if the logo in the phone UI differs from the supplied real app screenshot.
- Reject if the top-left avatar icon drifts from the default JuJuBit app screenshot.
- Reject if phone header chip/icon text is warped, melted, misspelled, duplicated, or unreadable.
- Reject if header chip/icon styling drifts far from the real JuJuBit reference screenshot: wrong chip colors, oversized/noisy icons, missing category rhythm, or off-brand icon choices.
- Reject if tab-row icons are blurry, noisy, or illegible when they add no proof value.
- Reject if the first-card grid background loses its horizontal/vertical grid lines when the real/reference card uses them.
- Reject if a physical miniature includes unsupported floating magic/effects/props, detached orbiting objects, transparent body parts, transparent armor, clear glass/ice limbs, or other details that cannot plausibly be 3D printed and painted.
- Reject if unchanged UI regions drift between iterations after the user requested a locked edit.
- Reject if the phone size, angle, or placement changes after being locked.
- Reject if the card height changes relative to the source app screenshot.
- Reject if the first card is stretched so large that its lower rounded edge or next-card hint disappears when the real UI reference shows it.
- Reject if the first-card model is too small relative to the card.
- Reject if the first-card model lacks 3D depth/contact shadow and reads like a flat cutout.
- Reject if the first-card model is fully trapped inside the image area with no controlled top-edge depth overflow when the intended card proof needs dimensionality.
- Reject if first-card model overflow escapes the phone screen/body or covers header chips, product text, `Customize`, or `Buy Now`.
- Reject if first-card model overflow crosses the left or right card boundaries. Only slight top-edge overflow is allowed.
- Reject if top-edge overflow is achieved by adding new head decorations, horns, crowns, feathers, plumes, ice spikes, halos, ears, hair ornaments, weapon pieces, or other silhouette changes that are not present on the outer-scene subject.
- Reject if the first-card model is cropped into a close-up, head-and-shoulders view, torso-only view, or otherwise fails to show the complete character/product silhouette.
- Reject if readable product title/descriptor text is missing from the first card when the real app card includes text.
- Reject if `Customize` / `Buy Now` disappear when they exist in the real app screenshot.
- Reject if the hero is clipped awkwardly or fully trapped inside the card when the intended app pattern is slight overflow.
- Reject if the featured outer-scene miniature and the first-card in-phone miniature are different subjects, different archetypes, or visibly inconsistent variants.
- Reject if the phone first-card subject changes the outer-scene subject's hand/arm pose, adds/removes a hand, changes left/right hand roles, changes which hand holds the weapon/prop, changes grip direction, hides a hand to avoid rendering it, alters visible hand anatomy, or invents a different hand gesture.
- Reject if the phone card simplifies, mutates, or reinterprets the selected subject's hands, fingers, gauntlets, sleeves, staff contact points, sword contact points, bow grip, shield grip, or open-hand gesture. The card figure may be scaled or slightly perspective-adjusted, but it cannot be a redesigned pose.
- Reject if the phone first-card weapon/prop contact point differs from the outer hero: gripping a staff head instead of the shaft, touching blade/edge/spike instead of handle, moving a shield from forearm to hand, changing bow hand/string hand, changing scythe grip point, or moving a weapon to the opposite side.
- Reject if subject consistency was judged only from whole-image similarity. Before marking `visual_pass`, inspect or crop the outer hero and phone card at review size and compare: head silhouette, shoulders/torso, left hand, right hand, weapon/prop contact point, base, and dominant colors. Any local mismatch in a conversion-critical part is `visual_blocked`.
- For group/party scenes, reject if the phone first-card subject is not clearly one of the actual outer-scene characters or if it changes that character's identity, costume, weapon, hand pose, base, or color palette.
- For group/party CPPs, reject phone first cards that cram too many characters into the card and weaken readability; prefer one primary hero or tight representative group crop.
- Reject if the screenshot is a pure marketing poster with no truthful app proof.
- Reject if text overlaps character faces, phone UI, or the product hero.
- Reject if the final upload target is `iPhone 6.5" Display` and the export is anything other than `2688x1242`.

## Required Workflow

1. **Collect inputs**
   - Platform: iOS CPP or Android CSL.
   - Source asset(s): ad image/video, campaign page, existing generated master, app screenshot, or reference image.
   - Campaign promise: what made the user click.
   - Target audience, theme, keyword cluster, and compliance risks.
   - Source-image map:
     - `preserve`: subject, scene, lighting, material, camera angle, style, and narrative elements to keep.
     - `extend`: what must be expanded into the full cross-screen master.
     - `remove`: ad-only items that must not enter store screenshots, such as Download CTA, App Store badge, unrelated logo, third-party marks, false UI, or overclaim text.

2. **Create or select a run folder**
   - Use the project `experiments/appstore-cpp/` or `experiments/googleplay-csl/` structure when present.
   - Example: `CPP-YYYYMMDD-NNN-<slug>`.
   - If revising a rejected direction, create a new folder unless the user explicitly asks to update the same run.

3. **Write the run docs**
   - `brief.yaml`: asset, platform, theme, promise, target user, source URLs, status gates.
   - `copy/cpp-copy.yaml` or CSL equivalent: page name, screenshot text, promotional text/description.
   - `qa/preflight-review.md`: App Store review preflight result. Complete this before image generation.
   - Note: `prompts/gpt-image-2-master.md` is written **after** preflight passes, during the Generation Gate step. Do not write the generation prompt before preflight.
   - `qa/design-checklist.md` or version review file.
   - `appstore-connect/submission-notes.md` or Play Console notes.
   - `metrics/metrics-template.csv` or equivalent.
   - If source files are in iCloud Drive, verify they are locally materialized before relying on them. If a read fails or file size is `0`, request/download the file before continuing.

4. **Preflight before image generation**
   - For iOS CPP, review the screenshot plan, copy, reference use, app UI/proof screen, promotional text, and deep link for App Store metadata compliance.
   - For Android CSL, review Feature Graphic, first 4 screenshots, short/full description, localization, device-frame usage, and Google Play policy risks before image generation.
   - Preflight is per locale. Record `locale`, screenshot copy, store copy, and pass/fail for each locale that will be submitted.
   - If all first three screenshots are pure advertising, concept art, or product posters with no real app experience or truthful product flow, fail preflight.
   - If the plan includes unavailable features, fake UI, price text, download CTA, rankings, competitor names, third-party IP risk, user data, violent/adult content, or unmarked paid content, fail preflight.
   - Continue only after preflight status is `pass`.

5. **Generation Gate** (runs after preflight passes, before any image pixels are generated)
   - Write `prompts/gpt-image-2-master.md` now — not before. The prompt file is the output of this step.
   - Before writing the prompt, explicitly record all of the following decisions in the prompt file header or in `brief.yaml`:
     - CPP type: emotion-led, product-proof-led, or function-flow-led.
     - Source fidelity: the three-list `preserve` / `extend` / `remove` extracted from the reference image.
     - Source promise: the exact ad click reason to preserve in the CPP.
     - Three-panel story: what each panel proves.
     - Master scene: one table/background/light/object system across all panels.
     - Whether app UI appears. If yes, name the exact real JuJuBit screenshot or UI element that is the source of truth.
     - Which crop provides App Store review proof of real app experience or current-version product flow.
     - Forbidden elements list: logo, App Store badge, Download CTA, fake UI, third-party style, school-like branding, ranking text.
     - Safe placement plan: which subjects, headlines, and UI elements go in each panel's safe x range (avoiding gutter danger zones).
     - Generation backend: normally `codex-direct`.
     - Native output target: ask for a wide panoramic master close to the CPP aspect ratio; do not promise exact pixel dimensions.
     - Local finishing path: `ai-base -> normalized master -> typography -> crop -> spacing preview`.
   - Only proceed to Step 6 when all decisions above are explicit.

6. **Design the master**
   - Decide whether the CPP is emotion-led, product-proof-led, or function-flow-led.
   - Start from the source image's actual visual direction, then extend it into the three-panel CPP story. Do not replace it with a generic fantasy, gift, or app-store template.
   - Use one coherent scene across all panels: same table, light, background, object world, and visual rhythm.
   - Describe crop zones as invisible planning constraints only; never ask for visual panels, borders, separators, or triptych frames.
   - Keep the hero subject consistent across the scene unless the user explicitly approves a separate detail/proof panel.
   - For gift/graduation: a strong pattern is `photo/app preview -> gift box -> figurine on desk`.
   - For dark fantasy/tabletop: avoid forced app UI; prioritize one continuous product-photo scene unless function proof is necessary.
   - Codex direct prompt wording should describe three invisible composition zones, not exact crop coordinates as visible design elements. Use phrases like "left hook area, center product proof area, right outcome area, separated only by natural table/background continuity."
   - After the master is generated, inspect the complete image against all eight rejection criteria before cropping:
     1. Reject if the master is mostly empty, blurred, unreadable, or lacks one coherent scene.
     2. Reject if the master does not visibly preserve and extend the supplied reference image.
     3. Reject if the master shows visible crop/panel boundaries or looks like three separate images placed side by side.
     4. Reject if the hero subject changes inconsistently between panels (e.g., full-body hero in one area and unrelated half-body in another).
     5. Reject if text was expected but the prompt produced a no-text image without prior approval.
     6. Reject if subjects are missing or tiny after normalization to `4130x2796`.
     7. Reject if it uses fake UI when real UI was required by the Generation Gate decisions.
     8. Reject if it only becomes readable after adding large local text boxes on top.
   - Rejected masters stay in `generated/` only if useful for history; mark them `not usable` in the QA file.
   - Do not proceed to crop if the master fails any of the above checks.

7. **Iterate safely**
   - When the user says only one region should change, preserve the rest of the image. Explicitly lock unchanged cards, props, text, and panels.
   - For phone UI fixes, modify only the phone screen or named card if requested.
   - Keep a version review note for each rejected or accepted visual version.
   - If a supposedly locked region changes, reject that version and re-run with stricter lock wording.

8. **Crop and preview**
   - For iOS CPP, run the local postprocess script when possible:
     - `bash scripts/cpp_postprocess.sh <base-or-master.png> <run-folder> vNNN`
   - Use deterministic cropping:
     - `CPP_01.png`: `1290x2796+0+0`
     - `CPP_02.png`: `1290x2796+1420+0`
     - `CPP_03.png`: `1290x2796+2840+0`
   - Create a spacing preview that places the cropped images side by side with visible gaps to simulate App Store display.
   - Check dimensions with `identify` or equivalent.
   - For Android CSL, follow `references/googleplay-csl-workflow.md`: Feature Graphic final `1024x500`, phone screenshots final `1080x1920`, and Google Play preview artifacts.
     <!-- Note: Google Play CSL 完整工作流由独立的 `gp-csl-designer` skill 处理。本 skill 的 CSL 支持仅限于从已完成的 iOS CPP 派生（Route 2 CPP-derived）。 -->

9. **QA gate**
   - Text uses Bebas Neue / Outfit or a documented approved fallback.
   - Text is readable in thumbnail scale.
   - No important element crosses gutter zones.
   - No unrelated logos, fake UI, school-like branding, or third-party style references.
   - Screenshot copy matches the ad promise and real app/product capability.
   - Promotional text is not keyword stuffing.
   - Final files match the target store size.

10. **Close the task**
   - Report changed files and final asset paths.
   - If the run is not ready for submission, state exact blockers.
   - If this CPP is submitted alongside an app update, note that the app update review may reset CPP keyword association — confirm expected traffic routing after approval.
   - If your team uses a shared agent output convention, write the result to the agreed output path.

### Landscape status file

For every JuJuBit landscape CPP candidate, write `qa/vNNN-status.yaml`.

Required fields:

- `schema_version: 1`
- `version: vNNN`
- `generation_backend`
- `ui_source_path`
- `visual_status`: `visual_pass`, `visual_blocked`, `prompt_ready`, or `draft`
- `export_status`: `export_pass`, `export_blocked`, or `not_exported`
- `top_level_copied`
- `final_size`
- `promo_text`
- `promo_text_chars`
- `ocr_text_gate`
- `physical_printability_gate`
- `card_geometry_gate`
- `subject_consistency_gate`
- `phone_scene_integration_gate`
- `reject_reasons`

Validate equivalent JSON data with `scripts.validate.validate_landscape_status` when possible. The top-level upload PNG must not be updated unless the status file says both `visual_pass` and `export_pass`.

## References

- Detailed JuJuBit workflow: `references/jujubit-cpp-csl-workflow.md`
- JuJuBit landscape single-image workflow: `references/jujubit-landscape-cpp-workflow.md`
- Codex direct GPT Image workflow: `references/codex-direct-generation.md`
- Real app UI manifest: `references/asset-manifest.md`
- Local postprocess and previews: `references/postprocess.md`
- Landscape status schema: `schemas/landscape_status_schema.json`
- Google Play CSL workflow: `references/googleplay-csl-workflow.md`
- Run doc templates: `references/run-doc-templates.md`
- App Store design spec: `references/design-spec-appstore.md`
- Google Play design spec: `references/design-spec-googleplay.md`
- General best practices: `references/best-practices.md`

## Legacy Scripts

Existing scripts can still validate older `design.md` / `plan.json` flows and build prompts.
Run from the skill root (`<skill-root>` is the directory where this skill is installed):

```bash
# cd <skill-root>
.venv/bin/python -m scripts.build_prompts \
  --design-md "<path>/design.md" \
  --plan-json "<path>/plan.json" \
  --out "<path>/prompts.md"
```

Use them only when the current run actually uses `plan.json`. For JuJuBit CPP run folders, prefer the document-first workflow above.
