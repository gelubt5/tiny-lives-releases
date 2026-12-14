#!/usr/bin/env bash
# Upload an MP4 to a public GitHub release of gelubt5/tiny-lives-releases
# and print its public download URL.   Usage: upload.sh file.mp4 [tag]
set -euo pipefail
F="$1"; TAG="${2:-storyframe-$(date -u +%Y%m%d-%H%M%S)}"
REPO=gelubt5/tiny-lives-releases
NAME="$(basename "$F")"
RID=$(gh api -X POST repos/$REPO/releases -f tag_name="$TAG" -f name="$TAG" \
      -f target_commitish=main -F draft=false -F prerelease=false --jq .id)
gh api -X POST "https://uploads.github.com/repos/$REPO/releases/$RID/assets?name=$NAME" \
   -H "Content-Type: video/mp4" --input "$F" --jq .browser_download_url
