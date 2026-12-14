#!/usr/bin/env bash
# ياخد فيديو + وقت البداية + وقت النهاية، ويطلع مقطع راسي ١٠٨٠×١٩٢٠
# الاستخدام: bash make_vertical.sh long.mp4 00:12:30 00:13:05
set -e

if [ "$#" -lt 3 ]; then
  echo "الاستخدام: bash make_vertical.sh <الفيديو> <البداية> <النهاية>"
  echo "مثال:      bash make_vertical.sh long.mp4 00:12:30 00:13:05"
  exit 1
fi

IN="$1"
START="$2"
END="$3"
OUT="${IN%.*}_${START//:/}-${END//:}_vertical.mp4"

ffmpeg -y -ss "$START" -to "$END" -i "$IN" \
  -vf "crop=ih*9/16:ih,scale=1080:1920" \
  -c:v libx264 -crf 20 -preset veryfast -c:a aac -b:a 160k \
  "$OUT"

echo "خلص: $OUT"
