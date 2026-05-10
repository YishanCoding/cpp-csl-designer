#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 3 ]; then
  echo "Usage: $0 <base-or-master.png> <run-folder> <version>" >&2
  exit 2
fi

input="$1"
run_dir="$2"
version="$3"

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

master="$generated_dir/${version}-master.png"
screen1="$generated_dir/${version}-CPP_01.png"
screen2="$generated_dir/${version}-CPP_02.png"
screen3="$generated_dir/${version}-CPP_03.png"
preview="$qa_dir/${version}-appstore-spacing-preview.png"
preview_small="$qa_dir/${version}-appstore-spacing-preview-1800.png"

input_size="$(identify -format '%wx%h' "$input")"
echo "Input: $input_size $input"

magick "$input" -resize 4130x2796^ -gravity center -extent 4130x2796 "$master"

magick "$master" -crop 1290x2796+0+0 +repage "$screen1"
magick "$master" -crop 1290x2796+1420+0 +repage "$screen2"
magick "$master" -crop 1290x2796+2840+0 +repage "$screen3"

spacer_dir="$(mktemp -d "${TMPDIR:-/tmp}/cpp-spacer-XXXXXX")"
spacer1="$spacer_dir/spacer1.png"
spacer2="$spacer_dir/spacer2.png"
trap 'rm -rf "$spacer_dir"' EXIT
magick -size 90x2796 xc:'#f2f2f7' "$spacer1"
cp "$spacer1" "$spacer2"
magick "$screen1" "$spacer1" "$screen2" "$spacer2" "$screen3" +append "$preview"
magick "$preview" -resize 1800x "$preview_small"

identify -format '%i %wx%h\n' "$master" "$screen1" "$screen2" "$screen3" "$preview" "$preview_small"
