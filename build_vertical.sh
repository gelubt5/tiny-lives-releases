# bash build_vertical.sh <episode_dir>  -> <episode_dir>/vertical.mp4
# Romanian vertical episode with the drawn narrator Nea Lucică (1080x1920): title on top, the 16:9 scene,
# word-chunk captions under it, the narrator (narrator.py) at the bottom. -14 LUFS.
set -e
TK=$(cd "$(dirname "$0")" && pwd); D=$(cd "$1" && pwd)
bash "$TK/build.sh" "$D" "$D/horiz.mp4"
python3 "$TK/narrator.py" "$D"
python3 "$TK/short_subs.py" "$D"
python3 - "$D/subs.ass" <<'PY'
import sys
p = sys.argv[1]; s = open(p).read()
s = s.replace("Style: Title,Bangers,104,", "Style: Title,Bangers,92,").replace(",1,7,4,8,60,60,250,1", ",1,7,4,8,50,50,130,1")
s = s.replace("Style: Cap,Bangers,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,1,7,4,2,60,60,470,1",
              "Style: Cap,Bangers,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,1,7,4,8,50,50,945,1")
open(p, "w").write(s)
PY
cd "$D"
ffmpeg -v error -y -i horiz.mp4 -i narrator.mov -filter_complex "[0:v]split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=24:3,eq=brightness=-0.2:saturation=0.75[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:300[v1];[v1][1:v]overlay=0:1100:shortest=0:eof_action=pass[v2];[v2]ass=subs.ass:fontsdir=/root/.fonts[v]" -map "[v]" -map 0:a -af loudnorm=I=-14:TP=-1.5 -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart vertical.mp4
