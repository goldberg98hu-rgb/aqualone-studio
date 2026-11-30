#!/bin/bash
# fakecheck.sh epXX : sheet + error check using base durations (no audio)
EP=$1; mkdir -p ${EP}_out
python3 -c "
import json,$EP as M
t=0;cl=[]
for c in M.CLIPS: cl.append(dict(n=c['n'],start=t,dur=c['dur'],speech=[])); t+=c['dur']
json.dump(dict(total=t,clips=cl),open('${EP}_out/timeline.json','w'));print('base',t)"
python3 chk.py $EP | tail -4; python3 sheet2.py $EP 0.6 ${EP}_out/sheet.png; rm ${EP}_out/timeline.json
