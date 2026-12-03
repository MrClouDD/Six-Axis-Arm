#!/usr/bin/env bash
# Regenerates assets/images from the talk PDF. Only Ajitesh's own photos and diagrams are
# extracted (see assets/provenance.csv); never add images from the Annin AR4 MK5 manual.
# Usage: scripts/prepare_media.sh TALK_PDF
#        scripts/prepare_media.sh --video INPUT_VIDEO START END [CROP]
#          e.g. --video demo.mp4 00:00:06 00:00:16 720:720:0:120   (CROP = ffmpeg crop=w:h:x:y)
set -euo pipefail
cd "$(dirname "$0")/.."
I=assets/images; V=assets/video; mkdir -p "$I" "$V"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT

if [ "${1:-}" = "--video" ]; then
  in=$2; start=$3; end=$4; crop=${5:+crop=$5,}
  ffmpeg -y -loglevel error -ss "$start" -to "$end" -i "$in" -an -map_metadata -1 \
    -vf "${crop}scale=-2:720" -c:v libx264 -crf 28 -preset slow -pix_fmt yuv420p -movflags +faststart "$V/hero.mp4"
  ffmpeg -y -loglevel error -i "$V/hero.mp4" -frames:v 1 -map_metadata -1 "$tmp/poster.png"
  convert "$tmp/poster.png" -strip -quality 82 "$V/hero-poster.jpg"
  exit 0
fi

pdf=$1
# Embedded photos. -p names files p-<page>-<index-within-run>; indices come from `pdfimages -list`.
for pg in 1 2 5 6 7 11; do pdfimages -png -p -f "$pg" -l "$pg" "$pdf" "$tmp/p"; done
photo() { convert "$tmp/$1" -auto-orient -strip -resize '1600x1600>' -quality 82 "$I/$2"; }
photo p-001-000.png arm-side.jpg
photo p-002-000.png arm-back.jpg
photo p-005-024.png build-1.jpg
photo p-005-025.png build-2.jpg
photo p-005-026.png build-3.jpg
photo p-006-013.png electronics-1.jpg
photo p-006-014.png electronics-2.jpg
photo p-007-000.png fault-j2.jpg
photo p-007-001.png fault-j5.jpg
photo p-007-002.png fault-j6.jpg
photo p-007-003.png fault-opto.jpg
photo p-011-000.png pick-and-place.jpg
convert "$tmp/p-006-000.png" -strip -depth 8 "$I/hmi-screenshot.png"

# Diagrams: slides rendered at 200 dpi (2667x1500), then cropped.
for pg in 5 8 9 10; do pdftoppm -r 200 -png -f "$pg" -l "$pg" "$pdf" "$tmp/slide"; done
diagram() { convert "$tmp/$1" -crop "$2" +repage -strip -resize '1600x>' -colors 128 "PNG8:$I/$3"; }
diagram slide-05.png 1470x462+120+296  diagram-assembly-loop.png
diagram slide-05.png 914x788+1630+296  diagram-commissioning.png
diagram slide-08.png 2424x736+120+280  diagram-xbox-linux.png
diagram slide-09.png 2464x784+120+280  diagram-two-paths.png
diagram slide-10.png 2424x832+120+280  diagram-deadman.png
