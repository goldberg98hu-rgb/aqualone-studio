"""Turn a LastStickman_EPxx_upload.txt into a queue item dict."""
import re, sys, json
def parse(path, ep, series="last-stickman"):
    s = open(path).read()
    sec = lambda name: re.search(name + r":?\n(.*?)(?:\n\n[A-Z ]+(?:\(.*?\))?:\n|\Z)", s, re.S).group(1).strip()
    title = sec(r"TITLE \(use this one\)")
    alts = [l[2:].strip() for l in sec(r"BACKUP TITLES \(swap in after 48 h if click-through is low\)").splitlines() if l.startswith("- ")]
    desc = s.split("DESCRIPTION:\n", 1)[1].split("\n\nTAGS:", 1)[0].strip()
    desc = re.sub(r"\n#.*$", "\n#stickman #animation #laststickman", desc)
    tags = [t.strip() for t in s.split("TAGS:\n", 1)[1].split("\n", 1)[0].split(",")]
    pinned = s.split("PINNED COMMENT:\n", 1)[1].split("\n\n", 1)[0].strip()
    return dict(id=f"ls-ep{ep:02d}", series=series, ep=ep, title=title, alt_titles=alts, description=desc, tags=tags,
                pinned_comment=pinned, branch=f"q/ls-ep{ep:02d}", status="ready")
if __name__ == "__main__":
    print(json.dumps(parse(sys.argv[1], int(sys.argv[2])), indent=1))
