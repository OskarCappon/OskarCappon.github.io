#!/bin/sh
# Maakt webversies van de originele foto's in images/ (alleen macOS: gebruikt sips).
# Per foto: <naam>.jpg (max 1600 px breed) en, voor brede foto's, <naam>-800.jpg.
# De site kiest zelf de juiste versie.
# Geen AVIF: macOS maakt AVIF als raster van tegels, en veel browsers tonen dat niet.
# Gebruik (vanuit de hoofdmap): sh tools/images.sh
set -e
SRC=images
OUT=src/assets/img
mkdir -p "$OUT"
TMP=$(mktemp -d)
for f in "$SRC"/*.jpg; do
  n=$(basename "$f" .jpg)
  if sips -g space "$f" | grep -q 'space: Gray'; then
    sips -s format jpeg -s formatOptions normal --matchTo "/System/Library/ColorSync/Profiles/sRGB Profile.icc" "$f" --out "$TMP/$n.jpg" >/dev/null
    f="$TMP/$n.jpg"
  fi
  w=$(sips -g pixelWidth "$f" | awk '/pixelWidth/{print $2}')
  if [ "$w" -le 1600 ]; then
    cp "$f" "$OUT/$n.jpg"
  else
    sips -s format jpeg -s formatOptions normal --resampleWidth 1600 "$f" --out "$OUT/$n.jpg" >/dev/null
  fi
  if [ "$w" -gt 1000 ]; then
    sips -s format jpeg -s formatOptions normal --resampleWidth 800 "$f" --out "$OUT/$n-800.jpg" >/dev/null
  fi
  echo "ok $n"
done
rm -rf "$TMP"

