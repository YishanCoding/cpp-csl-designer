# Run Document Templates

## `brief.yaml`

```yaml
schema_version: 1
run_id: CPP-YYYYMMDD-NNN-slug
platform: ios_cpp # ios_cpp | android_csl
app: JuJuBit
locale: en-US
theme: ""
campaign_promise: ""
target_audience: ""
keyword_cluster: []
generation_backend: codex-direct
status:
  preflight: pending
  generation: pending
  qa: pending
source_assets:
  - id: source-ad-001
    path: source/source-ad.png
    role: ad_reference
    notes: ""
source_reference:
  preserve: []
  extend: []
  remove: []
real_ui_assets:
  manifest: assets/app-ui/manifest.yaml
  selected_ids: []
risks:
  compliance: []
  design: []
  production: []
```

## `copy/cpp-copy.yaml`

```yaml
schema_version: 1
platform: ios_cpp
locale: en-US
cpp_name: ""
promotional_text: ""
screenshots:
  - slot: 1
    headline: ""
    subline: ""
    proof_type: hook
  - slot: 2
    headline: ""
    subline: ""
    proof_type: product_proof
  - slot: 3
    headline: ""
    subline: ""
    proof_type: outcome
forbidden_claims_checked: true
```

## `copy/csl-copy.yaml`

```yaml
schema_version: 1
platform: android_csl
locale: en-US
listing_name: ""
short_description: ""
full_description: ""
feature_graphic:
  headline: ""
screenshots:
  - slot: 1
    headline: ""
    subline: ""
  - slot: 2
    headline: ""
    subline: ""
  - slot: 3
    headline: ""
    subline: ""
  - slot: 4
    headline: ""
    subline: ""
forbidden_claims_checked: true
```

## `metrics/metrics-template.csv`

```csv
date,platform,locale,run_id,variant,status,impressions,product_page_views,installs,taps,conversion_rate,notes
```
