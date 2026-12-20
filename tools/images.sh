#!/bin/sh
# Maakt webversies van de originele foto's in images/ (alleen macOS: gebruikt sips).
# Per foto: <naam>.jpg + <naam>.avif (max 1600 px breed) en, voor brede foto's,
# <naam>-800.jpg + <naam>-800.avif. De site kiest zelf de juiste versie.
# Gebruik (vanuit de hoofdmap): sh tools/images.sh
set -e
SRC=images
OUT=src/assets/img
mkdir -p "$OUT"
TMP=$(mktemp -d)
for f in "$SRC"/*.jpg; do
  n=$(basename "$f" .jpg)
  # Grijswaardenfoto's eerst naar sRGB: browsers tonen grijze AVIF niet altijd.
  if sips -g space "$f" | grep -q 'space: Gray'; then
    sips -s format jpeg -s formatOptions normal --matchTo "/System/Library/ColorSync/Profiles/sRGB Profile.icc" "$f" --out "$TMP/$n.jpg" >/dev/null
    f="$TMP/$n.jpg"
  fi
  w=$(sips -g pixelWidth "$f" | awk '/pixelWidth/{print $2}')
  if [ "$w" -le 1600 ]; then
    cp "$f" "$OUT/$n.jpg"
    sips -s format avif -s formatOptions 40 "$f" --out "$OUT/$n.avif" >/dev/null
  else
    sips -s format jpeg -s formatOptions normal --resampleWidth 1600 "$f" --out "$OUT/$n.jpg" >/dev/null
    sips -s format avif -s formatOptions 40 --resampleWidth 1600 "$f" --out "$OUT/$n.avif" >/dev/null
  fi
  if [ "$w" -gt 1000 ]; then
    sips -s format jpeg -s formatOptions normal --resampleWidth 800 "$f" --out "$OUT/$n-800.jpg" >/dev/null
    sips -s format avif -s formatOptions 40 --resampleWidth 800 "$f" --out "$OUT/$n-800.avif" >/dev/null
  fi
  echo "ok $n"
done
rm -rf "$TMP"
