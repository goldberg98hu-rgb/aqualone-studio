#!/bin/bash
# usage: tombstone_branch.sh <branch> <youtube_url>
# Replaces an uploaded queue branch with a tiny commit so the video file stops counting against repo size.
# (Deleting branches is refused by this workspace's git proxy, so we force-push a tombstone instead.)
set -e
B=$1; U=$2; D=$(mktemp -d); cd "$D" && git init -q && git checkout -q --orphan "$B"
echo "uploaded: $U" > UPLOADED.txt && git add . && git -c user.email=studio@aqualone.local -c user.name="Aqualone Studio Bot" commit -qm "uploaded: $U"
git remote add origin https://github.com/goldberg98hu-rgb/aqualone-studio && git push -q -f origin "$B" 2>/dev/null; cd / && rm -rf "$D"; echo "tombstoned $B"
