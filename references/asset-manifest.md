# Real App UI Asset Manifest

## Purpose

When a CPP/CSL plan says "use real JuJuBit UI", the agent must point to a real screenshot source. Do not invent or approximate app UI unless the task is explicitly a draft.

Default project location:

```text
assets/app-ui/manifest.yaml
assets/app-ui/ios/
assets/app-ui/android/
```

If this manifest is missing and no screenshot path is provided by the user, stop before image generation for any function-flow or app-proof design.

## Manifest Template

```yaml
schema_version: 1
app: JuJuBit
updated_at: "YYYY-MM-DD"
app_version: ""
source_owner: ""
locales:
  - en-US
screens:
  - id: ios-create-flow-001
    platform: ios
    locale: en-US
    path: assets/app-ui/ios/create-flow-001.png
    screen_name: Create flow
    source: real_app_screenshot
    app_version: ""
    safe_for_store: true
    contains_personal_data: false
    allowed_usage:
      - cpp
      - app-proof
    notes: "Describe -> preview -> customize flow."
  - id: android-result-001
    platform: android
    locale: en-US
    path: assets/app-ui/android/result-001.png
    screen_name: Result proof
    source: real_app_screenshot
    app_version: ""
    safe_for_store: true
    contains_personal_data: false
    allowed_usage:
      - csl
      - product-proof
    notes: ""
```

## Validation Rules

- `path` must exist and be readable before generation.
- iCloud Drive files must be local/materialized before use.
- `safe_for_store: false` screenshots cannot be used in final assets.
- `contains_personal_data: true` requires redaction or replacement with demo data before use.
- Locale-specific UI must match the target store locale unless explicitly approved as a draft.

## iCloud Drive Handling

If a file path is under iCloud Drive and reading fails:

```bash
ls -l "<path>"
brctl download "<path>"
```

If the file remains unavailable, stop and ask the user to download or provide the screenshot locally.
