#!/bin/bash
# usage: go.sh epXX -> renders (with verify/retry) + muxes + thumbnail
EP=$1; cd "$(dirname "$0")"; O=${EP}_out
N=$(python3 -c "import json;print(int(json.load(open('$O/timeline.json'))['total']*30))"); H=$((N/2))
part() { # name f0 f1
  for try in 1 2 3; do
    python3 rend.py $EP $2 $3 $O/$1.mp4 2>>$O/err.log
    got=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 $O/$1.mp4 2>/dev/null)
    [ "$got" = "$(($3-$2))" ] && return 0
    echo "retry $1 got=$got" >> $O/go.log
  done; return 1; }
part a 0 $H & part b $H $N & wait
printf "file a.mp4\nfile b.mp4\n" > $O/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $O/list.txt -i $O/mix48.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart $O/video.mp4 2>>$O/err.log
python3 thumb.py $EP >> $O/go.log 2>&1
echo DONE $EP $(ffprobe -v error -show_entries format=duration -of csv=p=0 $O/video.mp4) >> $O/go.log
