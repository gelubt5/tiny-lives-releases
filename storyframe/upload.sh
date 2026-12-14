#!/usr/bin/env bash
# Upload an MP4 to Leo (leo.tlx.life/mcp-upload.php) and print Leo's JSON
# reply: {"ok":true,"file":"uploads/videos/...mp4","url":"https://...","size":N}
# Usage: LEO_UPLOAD_KEY=... upload.sh file.mp4
set -euo pipefail
: "${LEO_UPLOAD_KEY:?LEO_UPLOAD_KEY missing}"
curl -sS --fail-with-body --max-time 300 \
  -H "Authorization: Bearer $LEO_UPLOAD_KEY" \
  -F "file=@$1" https://leo.tlx.life/mcp-upload.php
echo
