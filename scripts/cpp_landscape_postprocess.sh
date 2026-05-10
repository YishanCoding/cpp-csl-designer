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

input_size="$(identify -format '%wx%h' "$input")"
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
- active_screenshot_group: iPhone 6.5" Display
- final: $final
- final_size: $final_size
- preview: $preview
- preview_size: $preview_size

This script only performs deterministic resize/crop/export. Use it after the landscape CPP image has already passed visual and App Store preflight QA.
EOF

identify -format '%i %wx%h\n' "$final" "$preview"
