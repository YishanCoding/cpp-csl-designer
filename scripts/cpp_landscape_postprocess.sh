#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 3 ]; then
  echo "Usage: $0 <base-or-final.png> <run-folder> <version>" >&2
  exit 2
fi

input="$1"
run_dir="$2"
version="$3"

target_w=2688
target_h=1242
target_ratio="$(awk "BEGIN { printf \"%.6f\", $target_w / $target_h }")"

if ! command -v magick >/dev/null 2>&1; then
  echo "ImageMagick 'magick' command is required." >&2
  exit 1
fi

if ! command -v identify >/dev/null 2>&1; then
  echo "ImageMagick 'identify' command is required." >&2
  exit 1
fi

if [ ! -f "$input" ]; then
  echo "Input image not found: $input" >&2
  exit 1
fi

generated_dir="$run_dir/generated"
qa_dir="$run_dir/qa"
mkdir -p "$generated_dir" "$qa_dir"

final="$generated_dir/${version}-landscape-6.5.png"
preview="$qa_dir/${version}-landscape-6.5-preview.png"
review="$qa_dir/${version}-landscape-export.md"

input_w="$(identify -format '%w' "$input")"
input_h="$(identify -format '%h' "$input")"
input_size="${input_w}x${input_h}"
input_pixels="$(awk "BEGIN { printf \"%d\", $input_w * $input_h }")"
input_ratio="$(awk "BEGIN { printf \"%.6f\", $input_w / $input_h }")"
ratio_delta="$(awk "BEGIN { d = $input_ratio - $target_ratio; if (d < 0) d = -d; printf \"%.6f\", d }")"
scale_factor="$(awk "BEGIN { sx = $target_w / $input_w; sy = $target_h / $input_h; s = sx > sy ? sx : sy; printf \"%.3f\", s }")"

warnings=()
if awk "BEGIN { exit !($input_w < 2500) }"; then
  warnings+=("input width below 2500px; verify visual sharpness before upload")
fi
if awk "BEGIN { exit !($input_pixels < 3000000) }"; then
  warnings+=("input below 3MP; export_pass does not mean visual_pass")
fi
if awk "BEGIN { exit !($scale_factor > 1.5) }"; then
  warnings+=("upscale factor above 1.5x; inspect text and phone UI carefully")
fi
if awk "BEGIN { exit !($ratio_delta > 0.08) }"; then
  warnings+=("input aspect ratio differs from 2688x1242; center crop may remove important content")
fi

echo "Input: $input_size $input"

magick "$input" -resize "${target_w}x${target_h}^" -gravity center -extent "${target_w}x${target_h}" "$final"
magick "$final" -resize 1344x621 "$preview"

final_size="$(identify -format '%wx%h' "$final")"
preview_size="$(identify -format '%wx%h' "$preview")"

if [ "$final_size" != "${target_w}x${target_h}" ]; then
  echo "Landscape CPP export has wrong size: $final_size" >&2
  exit 1
fi

cat > "$review" <<EOF
# Landscape CPP Export

- input: $input
- input_size: $input_size
- input_pixels: $input_pixels
- input_aspect_ratio: $input_ratio
- target_aspect_ratio: $target_ratio
- aspect_ratio_delta: $ratio_delta
- export_scale_factor: $scale_factor
- active_screenshot_group: iPhone 6.5" Display
- final: $final
- final_size: $final_size
- preview: $preview
- preview_size: $preview_size
- warnings:
$(if [ "${#warnings[@]}" -eq 0 ]; then
    echo "  - none"
  else
    for warning in "${warnings[@]}"; do
      echo "  - $warning"
    done
  fi)

This script only performs deterministic resize/crop/export. Use it after the landscape CPP image has already passed visual and App Store preflight QA.
EOF

identify -format '%i %wx%h\n' "$final" "$preview"
