#!/bin/bash
# usage: push_queue_item.sh <branch> <video.mp4> <thumbnail.jpg|png>
# Pushes the files to their own orphan branch so the raw URLs work and main stays small.
set -e
B=$1; V=$2; T=$3; D=$(mktemp -d)
cd "$D" && git init -q && git checkout -q --orphan "$B"
cp "$V" video.mp4; ext="${T##*.}"; cp "$T" "thumbnail.$ext"
git add . && git -c user.email=studio@aqualone.local -c user.name="Aqualone Studio Bot" commit -qm "queue: $B"
git remote add origin https://github.com/goldberg98hu-rgb/aqualone-studio
for i in 1 2 3; do git push -q -f origin "$B" 2>/dev/null && break; sleep 5; done
cd / && rm -rf "$D"; echo "pushed $B"
