#!/bin/bash
# finish.sh epXX : name outputs for delivery
EP=$1; N=${EP:2}; cd "$(dirname "$0")"
cp ${EP}_out/video.mp4 LastStickman_EP${N}.mp4 && cp ${EP}_out/thumbnail.jpg LastStickman_EP${N}_thumbnail.jpg && python3 pack.py $EP >/dev/null && \
ffprobe -v error -show_entries format=duration,size -of csv=p=0 LastStickman_EP${N}.mp4
