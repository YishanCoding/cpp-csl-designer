#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 4 ]; then
  echo "Usage: $0 <feature|screen|panorama> <input.png> <run-folder> <version>" >&2
  exit 2
fi

mode="$1"
input="$2"
run_dir="$3"
version="$4"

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

input_size="$(identify -format '%wx%h' "$input")"
echo "Input: $input_size $input"

case "$mode" in
  feature)
    out="$generated_dir/${version}-feature-graphic.png"
    magick "$input" -resize 1024x500^ -gravity center -extent 1024x500 "$out"
    identify -format '%i %wx%h\n' "$out"
    ;;
  screen)
    out="$generated_dir/${version}-Screen01.png"
    magick "$input" -resize 1080x1920^ -gravity center -extent 1080x1920 "$out"
    identify -format '%i %wx%h\n' "$out"
    ;;
  panorama)
    pano="$generated_dir/${version}-panorama.png"
    screen1="$generated_dir/${version}-Screen01.png"
    screen2="$generated_dir/${version}-Screen02.png"
    preview="$qa_dir/${version}-googleplay-preview.png"
    magick "$input" -resize 2160x1920^ -gravity center -extent 2160x1920 "$pano"
    magick "$pano" -crop 1080x1920+0+0 +repage "$screen1"
    magick "$pano" -crop 1080x1920+1080+0 +repage "$screen2"
    magick "$screen1" "$screen2" +append "$preview"
    identify -format '%i %wx%h\n' "$pano" "$screen1" "$screen2" "$preview"
    ;;
  *)
    echo "Unknown mode: $mode" >&2
    exit 2
    ;;
esac
