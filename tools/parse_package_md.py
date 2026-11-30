"""Turn a *_youtube_package.md (The Waterline / The Rounds format) into a queue item dict."""
import re
def sections(s):
    out = {}; cur = None
    for line in s.splitlines():
        m = re.match(r"^## (\w[\w ]*)", line)
        if m: cur = m.group(1).strip().lower(); out[cur] = []; continue
        if cur: out[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}
def clean_desc(d, hashtags):
    d = re.sub(r"\nChapters\n(?:\d+:\d\d.*\n?)+", "\n", d)          # chapters OFF for story videos
    d = re.sub(r"\n#\S.*$", "", d.strip())                          # replace hashtag line
    return re.sub(r"\n{3,}", "\n\n", d).strip() + "\n\n" + hashtags
def parse(path, sid, series, ep, hashtags):
    s = open(path, encoding="utf-8").read(); S = sections(s)
    tkey = next(k for k in S if k.startswith("title"))
    opts = [re.sub(r"\s*\(\d+ chars\).*$", "", re.sub(r"^\d+\.\s*", "", l)).replace("←", "").replace("recommended", "").strip()
            for l in S[tkey].splitlines() if re.match(r"^\d+\.", l)]
    if not opts: opts = [l.strip() for l in S[tkey].splitlines() if l.strip()][:1]
    if "alternative titles" in S:
        opts += [re.sub(r"^\d+\.\s*", "", l).strip().strip('"') for l in S["alternative titles"].splitlines() if re.match(r"^\d+\.", l)]
    tags = [t.strip() for t in (S.get("tags") or S.get("keywords", "")).replace("\n", ",").split(",") if t.strip()]
    return dict(id=sid, series=series, ep=ep, title=opts[0], alt_titles=opts[1:], description=clean_desc(S["description"], hashtags),
                tags=tags[:12], pinned_comment=S.get("pinned comment", "").strip(), branch=f"q/{sid}", status="ready")
