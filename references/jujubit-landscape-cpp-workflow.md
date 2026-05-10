# JuJuBit Landscape CPP Workflow

Use this workflow when the task is:

- one ad asset -> one horizontal App Store CPP screenshot
- JuJuBit fantasy / tabletop / figurine direction
- app proof shown inside a phone or embedded UI region
- no 3-screen panoramic crop flow

This document captures the requirements that were repeatedly clarified during the May 2026 JuJuBit landscape CPP sessions.

## 1. When to use this workflow

Use it when all are true:

- The user wants a single horizontal CPP image.
- The source of truth is an existing ad image.
- The screenshot must be uploadable to App Store Connect.
- The composition must combine ad emotion and truthful JuJuBit app proof.

Do not use it for:

- 3-screen panoramic portrait CPP
- generic moodboards
- pure poster art with no app proof

## 2. Session-derived user requirements

### Source fidelity

- The ad asset is the visual source of truth.
- Preserve the miniature style, tabletop mood, lighting, and campaign promise from the ad.
- Extend the ad into a store screenshot, do not replace it with a new concept.
- For JuJuBit physical-miniature CPPs, the product must look physically manufacturable as a 3D printed/painted collectible. Do not turn fantasy effects into detached floating objects or transparent materials that cannot be printed.

### 3D-print physicality

- The featured miniature must be a solid, printable object on a base.
- Magic, snow, ice, flame, aura, crystals, wings, weapons, capes, and accessories must either be part of the solid sculpt or visibly attached to the character/base by a plausible support.
- Do not show detached floating snowflakes, orbiting crystals, floating spell symbols, levitating weapons, or suspended magic shards as if they are part of the product.
- Do not show transparent or glass-like body parts, transparent armor, clear ice limbs, clear floating effects, or see-through props as part of the miniature. Use opaque painted resin/plastic with blue-white highlights instead.
- Environmental ice crystals in the background are allowed only as scene props/background, not as disconnected pieces of the printed miniature.

### Horizontal composition

- The horizontal CPP is a single deliverable, not a crop master.
- The image should feel like one coherent tabletop scene.
- Use three invisible composition zones:
  - left = headline / hook
  - center = fantasy miniature hero group
  - right = app-proof phone

### Real JuJuBit UI fidelity

- The phone UI must match the supplied real JuJuBit screenshot.
- Every final or candidate run must record the exact UI source in `qa/vNNN-status.yaml` as `ui_source_path`. If no real app UI screenshot or manifest entry is available, the candidate can be `prompt_ready` or `draft`, but not `visual_pass`.
- Only the user-requested card may change.
- Everything else should remain aligned with the app:
  - top-left avatar logo
  - status bar
  - `Create Now` button
  - notification icon
  - category chips
  - card heights
  - lower cards
- Header chips, icons, and labels must remain clean and believable. Reject warped, misspelled, melted, duplicated, or unreadable chip/icon text. If small icon labels cannot render reliably, simplify them to clean text-only chips while preserving the real layout rhythm.
- Header chips and category icons should match the real JuJuBit screenshot style as closely as possible: orange outlined `Foryou` chip with small colorful icon, pale `JuJuMon` chip with blue creature icon, `Pop` chip with small avatar icon, and `Fantasy` chip with dark fantasy icon. If exact icons cannot be rendered reliably, use simplified but clean icons that preserve the same color family, size, and spacing. Do not invent large, noisy, or off-brand icons.
- The first-card image area must preserve the JuJuBit product-card grid background when the reference UI uses a grid. Do not replace the grid with a plain flat color, blurred wash, or textureless gradient.
- If the user locks the phone size and angle, keep them unchanged across iterations.
- The top-left avatar icon must match the default JuJuBit app screenshot exactly.
- If the tab-row icons render soft, noisy, or unreadable at screenshot scale, remove them and keep clean tab text only.
- If the composition shows a featured miniature outside the phone and also inside the first card, those two subjects must be the same character / same figurine concept.
- For multi-subject outer scenes such as an adventuring party, the phone first card does not need to show every outside subject. It should feature the most conversion-important hero miniature or a tight primary-group crop, usually one dominant character, while the outer scene can show the full group. Do not force the whole party into the phone card if it makes the proof cramped or weak.
- The selected phone-card subject must be visibly present in the outer scene and match that exact outer-scene character's silhouette, pose language, arm/hand posture, left/right hand roles, visible hand anatomy, hand count, weapon/prop grip, armor/clothing, base style, and color palette.
- Before generation, define the primary subject's hand/prop contract in the prompt, for example: `right hand holds staff downward, left hand relaxed open at side, both hands visible, no extra fingers, no alternate grip`. The phone first-card subject must reuse that contract instead of inventing a simplified or alternate pose.
- For every landscape CPP that shows the same product outside and inside the phone, write a `Subject Reproduction Contract` before generation. It must identify the primary subject and lock: head/helmet/hair silhouette, torso armor/clothing, left arm role, right arm role, exact weapon/prop type, exact weapon/prop contact point, hand gesture, base shape/details, and dominant colors. The prompt must say that the phone first-card is a scaled in-app product proof of this same contract, not a second character design.
- Avoid relying on vague phrases like `same subject`, `same character`, or `matching miniature` alone. They are insufficient because image models may redraw a similar variant. Use explicit local constraints such as `right hand grips the middle of the staff shaft, not the staff head`, `shield remains on left forearm`, `sword remains in right hand with blade angled down-left`, or `bow remains in left hand with right hand near string`.
- If the outer scene has multiple similar characters, explicitly identify the primary representative before generation. The phone card must show that same representative, not a similar alternate variant or newly invented figure.

### Card behavior

- The first card can be updated with a new hero and card text.
- Card height must remain fixed.
- Preserve the real JuJuBit card geometry: the first card should keep the same height/proportion as the source UI. In the landscape phone proof, show the first card's lower rounded edge and a small hint of the next card below when the reference screenshot does. Do not enlarge the first card until it fills the whole phone screen.
- The first-card hero must remain large, dominant, and conversion-focused relative to the card. Do not shrink the model until it reads like a weak thumbnail.
- The first-card hero must remain a full-body product image: head, torso, legs, weapon/prop when relevant, and base should all be visible. Do not crop it into a close-up portrait, head-and-shoulders image, or torso-only image.
- Aim for the full-body first-card hero to occupy roughly 92-98% of the card image area's height for character-led CPPs while keeping the full silhouette and base visible. Only parts already present in the outer-scene subject's original silhouette may slightly overflow above the card image boundary for depth.
- The first-card hero must read as a 3D miniature standing on or slightly in front of its base, with contact shadows, depth lighting, and subtle foreground overlap. Reject flat cutout-looking card subjects, tiny in-card subjects, and subjects that sit visually behind the card rather than projecting forward.
- For character-focused CPPs, the first-card hero should normally occupy about 92-98% of the available card image height while still showing the full silhouette and base. If it reads smaller than the outer-scene hero's proof value, reject it.
- The hero should create a subtle 3D overflow effect only at the top edge of the first-card image area, and only from existing silhouette elements already visible on the outer hero: existing hair, shoulder, helmet, or existing weapon tip. Do not add a new crown, horn, feather, tiara, plume, ice spike, halo, flame, sparkle, animal ear, headpiece, or extra ornament just to create overflow. The model must never extend outside the phone screen, outside the phone body, outside the left/right card boundaries, or over the app header/chips. Reject any overflow that escapes the phone or crosses into non-card UI.
- Overflow should be subtle, controlled, and must not hide app controls, product text, `Customize`, or `Buy Now`.
- The first card must keep product text below the image area. Include a concise product title and one short descriptor line that stay readable at screenshot scale. Do not leave the first card as image-only unless the real UI reference is image-only.
- Preserve the bottom CTA row when it exists in the real app screenshot. `Customize` and `Buy Now` must remain visible and legible.
- The featured outer-scene hero and the in-phone first-card hero must stay visually consistent in identity, silhouette, armor/clothing language, and product concept.
- Top-edge overflow is subordinate to subject consistency. If the outer subject has no suitable existing silhouette element for overflow, keep the subject fully inside the card rather than inventing new head decorations or props.
- In a party/group CPP, choose one primary representative character for the phone first card unless the user explicitly asks for a group card. The card subject should still clearly belong to the outer party concept, but readability and product-proof strength take priority over showing every party member.

### UI scene integration

- The phone should not feel pasted into the tabletop scene.
- Match warmth, contrast, shadow logic, and reflections to the physical environment.
- The phone screen should read as part of the same shot.
- The phone screen color grade must harmonize with the surrounding scene. Preserve JuJuBit UI readability, but adapt screen brightness, white point, saturation, and reflections so it does not look like a cold pasted screenshot in a warm/dark tabletop environment. Reject screens that are much brighter, flatter, cooler, or more saturated than the environment.
- The phone body and screen must feel physically present in the same environment: screen white point, green card saturation, black levels, glass reflections, side-edge highlights, and cast/contact shadows should reflect the surrounding scene color. In a blue ice cave, the phone glass should pick up cool blue reflections; in a warm candle scene, it should pick up warm highlights. Keep UI readable, but do not leave it looking like a clean ungraded screenshot pasted onto the photo.
- Do not build a landscape CPP by local collage, rectangular pasted source crops, black masks, hard alpha cutouts, or covering old ad text with dark blocks. If the available tool cannot produce a native one-shot or coherent image-to-image redraw, stop at prompt/spec and mark the image generation step blocked.
- Do not use the approved sample image as a bitmap base to patch over unless a clean layered file is available. Using the sample as a flattened base commonly leaves old character, old phone card, old CTA, or old text residue and must be rejected.
- Reject any output with visible old ad copy, App Store badges, tutorial captions, prompt text, previous-version text shadows, old character remnants, or mismatched card contents.

### Brand accent and depth rules

- Preserve the small orange brand accent shape above the left headline as a reusable landscape template element when it fits the composition.
- If headline text overlaps the hero subject, prefer real depth layering: let selected subject parts such as weapon tips, bows, horns, or capes come in front of the text when that improves dimensionality and readability.
- Do not let this layering hide entire words or break the headline beyond recognition. Use it as a controlled foreground effect only.

### Text rules

- The user explicitly accepted AI-baked text for the horizontal hero image.
- Keep text short and high confidence only.
- AI-baked text still needs a text gate. Before copying a final to the top-level upload PNG, record an OCR or manual text check in `qa/vNNN-status.yaml` under `ocr_text_gate`, including the expected headline. If a headline word is misspelled, the version is `visual_blocked`.
- For unattended batches, prefer local headline/subtitle typography once the visual scene passes QA; this is more stable than asking the image model to render long exact text.
- App Store Connect Promotional Text must be 170 characters or fewer. Count characters before writing `copy/cpp-copy.yaml`, `宣传文本.md`, or submission notes. If the supplied text is longer than 170 characters, rewrite it shorter and record the edited version.
- Use `scripts/check_promo_text.py --text "<promotional text>"` or an equivalent exact count before writing status files.
- Do not reuse the same headline, subtitle, and promotional text across a CPP batch unless the user explicitly asks for a control group.
- Each screenshot should express the specific source material's click reason, character archetype, and audience intent.
- Use the template copy as a pattern, not as a default for every asset. Direction-specific examples include `FORGE YOUR KNIGHT`, `CREATE YOUR VILLAIN`, `DESIGN YOUR HEROINE`, `YOUR OC AS A MINIATURE`, `FORGE YOUR DARK HERO`, and `GIFT A CUSTOM HERO`.
- Prefer:
  - `YOUR CHARACTER`
  - `MADE REAL`
  - `Customize a fantasy miniature`
  - `Made and shipped to your door`
- Avoid:
  - `Download`
  - App Store badges
  - `Free`
  - `#1`
  - `No skills needed`
  - `Generate in seconds`
  - exaggerated CTA buttons outside the real app UI

### Review and visual truthfulness

- The screenshot cannot be only a fantasy poster.
- It must provide truthful app proof:
  - real UI
  - current product flow
  - or truthful current-version result

## 3. Device-group export rule

For the current JuJuBit workflow discussed in session:

- Active screenshot group: `iPhone 6.5" Display`
- Acceptable horizontal export: `2688x1242`

Important:

- Even if `2778x1284` is accepted elsewhere in App Store Connect, do not mix it into a 6.5" group.
- For this workflow, treat `2688x1242` as the only valid horizontal final unless the user explicitly switches the screenshot group.

## 4. Safe-zone template for 2688x1242

Recommended planning bounds:

- outer safety margin: `x=96..2592`, `y=80..1162`
- copy-safe zone: `x=96..980`
- hero zone: `x=820..2100`
- app-proof zone: `x=1900..2592`
- soft-overlap band A: `x=820..1020`
- soft-overlap band B: `x=1900..2100`

Rules:

- Keep faces, phone UI, and critical copy out of overlap bands.
- Do not place major text over hero faces or the phone screen.

## 5. Required workflow

1. Collect the ad image, real JuJuBit UI screenshot, device group, and intended copy.
2. Record `preserve / extend / remove` from the ad.
3. Decide whether app proof is shown via phone mockup or embedded UI region.
4. Lock unchanged UI regions before making any phone-screen edit.
5. Generate the landscape image with explicit size-group intent, but do not assume native exact dimensions from GPT Image.
6. Reject pasted-looking phone compositions and logo drift.
7. Export the accepted result to `2688x1242`.
8. Validate actual pixel dimensions before upload.
9. Write `qa/vNNN-status.yaml`; copy to the top-level upload filename only if `visual_status: visual_pass` and `export_status: export_pass`.

## 6. Hard reject conditions

- Wrong final size for the active screenshot group
- Mixed size families inside one screenshot set
- Promotional Text longer than 170 characters
- Visible local-collage artifacts: rectangular pasted crops, hard masks, black cover blocks, mismatched lighting, source-image borders, or old asset residue
- Any old ad text, App Store badge, download CTA, tutorial caption, previous sample character, previous phone card, or previous screenshot shadow remains visible
- Fake or drifted JuJuBit logo
- Fake or drifted top-left avatar icon
- Warped, melted, misspelled, duplicated, or unreadable phone header chip/icon text
- Header chip/icon styling that drifts far from the real JuJuBit reference screenshot: wrong chip colors, oversized icons, noisy symbols, missing category rhythm, or off-brand icon choices
- Soft or unreadable tab-row icons when they are not essential to the proof
- Missing product-card grid lines in the phone first-card image area when the reference UI uses grid lines
- Physical miniature includes unsupported floating magic/effects/props, detached orbiting objects, transparent body parts, transparent armor, glass-like limbs, clear floating effects, or other details that cannot plausibly be 3D printed and painted
- Changed phone angle/scale after user locked it
- Changed card height
- First card is stretched so large that its lower rounded edge or next-card hint disappears when the real UI reference shows it
- First-card model rendered too small relative to the card
- First-card model lacks 3D depth, contact shadows, or slight foreground presence and reads like a flat sticker/cutout
- First-card hero is fully trapped inside the image area with no controlled top-edge depth overflow when the composition calls for app-proof dimensionality
- First-card hero overflows outside the phone screen/body or covers header chips, product text, `Customize`, or `Buy Now`
- First-card hero overflows across the left or right card boundaries; only slight top-edge overflow is allowed
- Top-edge overflow is achieved by adding new head decorations, horns, crowns, feathers, plumes, ice spikes, halos, ears, hair ornaments, weapon pieces, or other silhouette changes that are not present on the outer-scene subject
- First-card model cropped into a close-up, head-and-shoulders view, torso-only view, or otherwise missing the complete character/product silhouette
- Missing readable product title/descriptor text in the first card when the real app card includes text
- Missing `Customize` / `Buy Now` buttons when they exist in the source card layout
- Different featured subjects outside vs inside the phone when both are meant to represent the same promoted item
- Phone first-card subject changes the outer-scene subject's hand/arm pose, adds/removes a hand, changes left/right hand roles, changes which hand holds the weapon/prop, changes grip direction, hides a hand to avoid rendering it, alters visible hand anatomy, or invents a different hand gesture
- Phone card simplifies, mutates, or reinterprets the selected subject's hands, fingers, gauntlets, sleeves, staff contact points, sword contact points, bow grip, shield grip, or open-hand gesture. The card figure may be scaled or slightly perspective-adjusted, but it cannot be a redesigned pose
- Phone first-card weapon/prop contact point differs from the outer hero: gripping a staff head instead of the shaft, touching blade/edge/spike instead of handle, moving a shield from forearm to hand, changing bow hand/string hand, changing scythe grip point, or moving a weapon to the opposite side
- Subject consistency was judged only from whole-image similarity. Before marking `visual_pass`, inspect or crop the outer hero and phone card at review size and compare: head silhouette, shoulders/torso, left hand, right hand, weapon/prop contact point, base, and dominant colors. Any local mismatch in a conversion-critical part is `visual_blocked`
- For group/party scenes, phone first-card subject is not clearly one of the actual outer-scene characters or changes that character's identity, costume, weapon, hand pose, base, or color palette
- For group/party CPPs, reject phone first cards that cram too many characters into the card and weaken readability; prefer one primary hero or tight representative group crop.
- Poorly integrated phone screen that looks pasted
- Phone screen color/brightness/white point/saturation/reflections do not match the surrounding tabletop lighting, or the phone screen looks like a clean flat screenshot pasted over the scene
- No truthful app proof
- Long risky marketing copy
- Text over critical faces or UI
- Card edit spills into other UI regions without user approval

## 7. Practical prompt guidance

For a locked-edit iteration, include language like:

- keep phone size, angle, placement, and perspective unchanged
- keep all UI regions unchanged except the first card
- use the supplied JuJuBit app screenshot as the UI source of truth
- keep the top-left avatar logo identical to the reference
- keep the top-left avatar icon identical to the default app screenshot
- keep header chip/icon labels clean and readable; match the real JuJuBit screenshot chip rhythm and icon families as closely as possible; if exact icons distort, simplify to clean same-color-family icons rather than warped symbols
- preserve card heights and spacing
- preserve the first card's lower rounded edge and keep a small hint of the next card below, matching the real JuJuBit screenshot; do not let the first card fill the whole phone screen
- preserve the first-card grid background with clear horizontal and vertical grid lines behind the product miniature
- preserve readable first-card product text below the image area: concise title plus one short descriptor line
- preserve the bottom CTA row of the first card, including `Customize` and `Buy Now`
- keep the first-card hero visually dominant inside the card; do not reduce it to a small thumbnail; make it a 3D miniature with contact shadow, base shadow, and subtle depth overlap; allow only a small controlled top-edge overflow from an existing silhouette element already present on the outer hero, never outside the phone or over the app header
- keep the first-card hero at roughly 92-98% of the card image-area height; allow slight top overflow only, with strict left/right containment inside the card image area
- never invent new head decorations or props to create top overflow: no new crowns, horns, feathers, plumes, ice spikes, halos, ears, hair ornaments, or extra weapon parts unless they already exist on the outer-scene subject
- make every product detail physically printable: no detached floating magic, no orbiting crystals/snowflakes, no transparent limbs/armor/effects, and no unsupported props
- color-grade the phone screen to match the scene lighting while preserving UI readability
- integrate the phone body and screen into the environment using matching black point, screen white point, card saturation, glass reflections, edge highlights, and contact shadow; in cold scenes, add subtle cool reflections without making the UI unreadable
- keep the featured outer-scene hero and the first-card in-phone hero as the same subject
- for single-subject scenes, the in-phone first-card figure must be the same character as the center hero; match the outer hero's hand/arm posture, left/right hand roles, visible hand anatomy, number of hands, weapon grip/contact points, costume, weapon, base, and palette. For multi-subject scenes, name the selected outer-scene representative and keep the phone card matched to that exact figure
- state a hand/prop contract before generation, then reuse it in both the outer hero and phone card: which hand holds the weapon, which hand is open or relaxed, where the prop touches the hand, and which sleeves/gauntlets are visible
- state the exact weapon/prop contact point and forbidden alternatives, e.g. `right hand grips the middle of the staff shaft, not the staff head or spikes`; `right hand grips sword handle only, never the blade`; `left forearm carries shield, shield is not moved to the right hand`
- treat the phone first-card subject as a scaled product proof of the same miniature contract, not a redesigned second rendering
- for multi-character party scenes, use the phone first card to feature the primary hero or a tight representative crop rather than squeezing all outer-scene characters into the card
- preserve the small orange accent bar above the left headline
- if the hero overlaps headline text, allow selected foreground elements to pass in front of the text for controlled 3D depth
- integrate the phone with the tabletop scene using matched lighting, reflections, and color temperature
- allow only slight hero overflow beyond the first card image boundary

## 8. Batch-generation guardrails

For multi-image CPP batches, do not let workers self-certify only from dimensions or file presence.

- Each worker may create run docs, prompt, and candidate images, but final status must distinguish `visual_pass`, `visual_blocked`, and `export_pass`.
- `export_pass` only means `2688x1242`; it is not upload readiness.
- A candidate is upload-ready only when `visual_pass` and `export_pass` are both true.
- Each worker must write `qa/vNNN-status.yaml` using the landscape status schema. Free-form `DONE` is not enough for unattended batches.
- If three attempts still rely on local compositing or leave any pasted/mismatched artifacts, stop and mark `BLOCKED` instead of producing another draft.
- Keep blocked drafts in `generated/` for history, but do not copy them as the top-level upload PNG unless explicitly labelled `BLOCKED` in `qa/vNNN-review.md` and `宣传文本.md`.
- For JuJuBit landscape CPP final assets, workers must not create the final visual by local drawing, collage, alpha masks, template patching, or screenshot rebuilding. Local scripts may prepare docs, prompts, QA notes, copy, and deterministic resize/export only.
- The accepted visual base must come from a native image generation or image-to-image redraw pass that creates the tabletop scene, hero miniature, and phone proof together as one coherent image.
- When the user asks for unattended overnight generation, generate one final image per CPP direction from the main image-generation path, then save and export it as the next version. Do not delegate final image creation to workers that lack image-generation access.
- If a worker or local script cannot call the approved image-generation path, its output status must be `prompt_ready` or `blocked`, never `visual_pass`.
- Main-thread or human visual review is preferred. If the user explicitly requests unattended generation, the main thread must apply the strict hard reject checklist itself before saving the top-level PNG; doubtful candidates remain in `generated/` and are not copied to the upload filename.

## 9. Required status schema

Every candidate must produce `qa/vNNN-status.yaml` with at least:

```yaml
schema_version: 1
version: v007
generation_backend: codex-direct
ui_source_path: assets/app-ui/ios/default-home.png
visual_status: visual_pass
export_status: export_pass
top_level_copied: true
final_size: 2688x1242
promo_text: "From a single idea to a full party of custom miniatures."
promo_text_chars: 58
ocr_text_gate:
  required: true
  status: manual_review
  expected_headline: "WHAT IF YOUR IDEA BECAME REAL?"
  notes: "Headline and card text checked before copying top-level PNG."
physical_printability_gate:
  status: pass
  no_floating_parts: true
  no_transparent_product_parts: true
  notes: "All product elements are printable solid miniature details."
card_geometry_gate:
  status: pass
  card_height_matches_reference: true
  lower_edge_or_next_card_visible: true
  hero_large_enough: true
  top_overflow_only: true
  left_right_contained: true
  notes: "First card geometry and hero containment match JuJuBit reference."
subject_consistency_gate:
  status: pass
  outer_scene_primary_subject: "central black armored knight"
  phone_card_subject: "central black armored knight"
  subject_reproduction_contract: "same helmet silhouette, right hand grips sword handle, left forearm carries shield, same armor, same round base"
  matches_outer_subject: true
  hand_pose_matches_outer_subject: true
  left_right_hand_roles_match: true
  visible_hand_anatomy_matches: true
  weapon_grip_matches_outer_subject: true
  weapon_contact_point_matches: true
  no_hidden_or_simplified_hands: true
  local_crop_review_done: true
  notes: "Phone card depicts the same representative visible in the outer scene."
phone_scene_integration_gate:
  status: pass
  screen_color_matches_environment: true
  phone_lighting_matches_environment: true
  reflections_present: true
  notes: "Phone screen and body are color-graded into the tabletop lighting."
reject_reasons: []
```

Allowed statuses:

- `visual_pass`: visual composition, phone UI, text gate, source fidelity, and review proof all pass.
- `visual_blocked`: exported or not, but not upload-ready.
- `prompt_ready`: docs/prompt are ready but no approved generated visual exists.
- `draft`: useful iteration, not upload-ready.

Validate equivalent JSON with `schemas/landscape_status_schema.json` or `scripts.validate.validate_landscape_status`.

## 10. Final deliverable

Minimum final package:

- source ad reference path
- real app screenshot source path
- accepted landscape final at `2688x1242`
- `qa/vNNN-status.yaml`
- QA note listing any locked regions and any known compromises
