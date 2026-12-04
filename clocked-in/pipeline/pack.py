#!/usr/bin/env python3
"""Build the YouTube package (title, description with chapters, tags) from episode module + timeline.json.
usage: pack.py <ep_module> <outdir>  -> <outdir>/package.json"""
import sys, os, json, importlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodes"))
m = importlib.import_module(sys.argv[1]); od = sys.argv[2]
tl = json.load(open(f"{od}/timeline.json"))
def ts(s): s = int(s); return f"{s // 60}:{s % 60:02d}"
ch, seen = [], set()
for i, name in m.CHAPTERS:
    ch.append(f"{ts(tl[i]['start']) if i else '0:00'} {name}")
desc = "\n".join(m.DESC_TOP) + "\n\n" + "Chapters\n" + "\n".join(ch) + "\n\nFacts in this episode\n" + "\n".join("- " + f for f in m.FACTS) + \
       "\n\nSources consulted\n" + "\n".join("- " + s for s in m.SOURCES) + \
       "\n\nThe full series: https://www.youtube.com/playlist?list=PLYAJ9guc7b9g\n\n" + \
       "Written, voiced and directed by Aqualone Studios; characters and scripts are original; animation made with custom code and AI-assisted tools.\n\n" + " ".join(m.HASHTAGS)
json.dump(dict(title=m.TITLE, description=desc, tags=m.TAGS, comment=m.COMMENT), open(f"{od}/package.json", "w"), indent=1)
print(desc[:400]); print(len(desc))
