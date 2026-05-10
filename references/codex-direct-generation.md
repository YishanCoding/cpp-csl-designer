# Codex Direct GPT Image Workflow

## Backend Definition

`codex-direct` means the user asks Codex to generate or edit an image directly in the current conversation.

Operational consequences:

- Do not assume Codex can set `size=4130x2796`.
- Do not describe `4130x2796` as a native GPT Image requirement.
- Treat GPT Image output as a visual base, not as the final store asset.
- Always inspect and record the returned image's real dimensions before finishing.

## iOS CPP Size Contract

Final delivery remains:

```text
single screenshot: 1290 x 2796
virtual gutter:    130 px
3-screen master:   4130 x 2796
crop starts:       0, 1420, 2840
```

For Codex direct generation, ask for:

```text
A wide panoramic master close to a 1.48:1 aspect ratio, designed as one continuous scene with three invisible composition zones.
```

Do not ask the model to draw panel boundaries, crop lines, dividers, frames, or a triptych.

## Accept / Reject Threshold

Accept a Codex direct base only when all are true:

- It is a coherent panoramic composition, not a single centered object with empty side space.
- It has left / center / right visual hierarchy that can become three screenshots.
- Aspect ratio is reasonably close to `4130/2796 = 1.477`.
- Width is at least `2500px` or total pixels are at least `4MP`.
- It contains no baked final text unless the user explicitly requested a rough draft.
- It leaves clean text-safe space for local typography.
- Important faces, product heroes, phone screens, and UI cards are not near future gutter zones.

Reject when any are true:

- Low-resolution horizontal base such as ~`1800x800`.
- Single-object poster with no three-zone composition.
- Visible panel lines or three unrelated banners.
- Wrong subject or a direction that no longer resembles the ad/reference promise.
- Fake UI when real app UI is required.
- AI-generated text intended to be final store copy.

## Prompt Template

Use this structure and adapt the details:

```text
Create a seamless wide panoramic product-photography master for a store listing.
Use the attached reference image as the visual source of truth.

Preserve:
- [subject]
- [lighting / camera / material]
- [product promise]

Extend:
- Build one continuous table/background/light system across a left hook area, center product-proof area, and right outcome area.
- Leave clean negative space for local typography.
- Keep important subjects away from invisible crop/gutter danger areas.

Remove:
- Download CTA, App Store / Google Play badges, unrelated logos, third-party marks, ranking/price/free claims, fake UI.

Composition:
- Left area: [hook]
- Center area: [proof]
- Right area: [outcome]
- No visible panels, borders, dividers, frames, or crop marks.
- No final text; typography will be added locally.
```

## Local Finishing

After receiving a base:

1. Save as `generated/vNNN-ai-base.png`.
2. Run `identify generated/vNNN-ai-base.png`.
3. Write actual dimensions and accept/reject decision to `qa/vNNN-review.md`.
4. If accepted, normalize locally to the delivery master.
5. Add typography locally using approved fonts.
6. Crop final screenshots and create spacing preview.

Use:

```bash
bash /Users/yishan/.agents/skills/cpp-csl-designer/scripts/cpp_postprocess.sh \
  generated/vNNN-ai-base.png \
  <run-folder> \
  vNNN
```
