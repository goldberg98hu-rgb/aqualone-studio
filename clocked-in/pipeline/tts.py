"""Piper TTS wrapper with content-hash cache. Free local voice (en-us-ryan-high)."""
import os, re, hashlib, subprocess, wave
VOICE = os.environ.get("PIPER_VOICE", "/tmp/voice/en-us-ryan-high.onnx")
LENGTH = "1.12"
FIX = [(r"\b1281\b", "twelve eighty-one"), (r"\b1326\b", "thirteen twenty-six"), (r"\b1596\b", "fifteen ninety-six"),
       (r"\b1858\b", "eighteen fifty-eight"), (r"\bGaol\b", "Jail"), (r"gongfermor", "gong-fermor"), (r"\bWat\b", "Watt")]

def norm(t):
    for a, b in FIX: t = re.sub(a, b, t)
    return t

def say(text, cache):
    os.makedirs(cache, exist_ok=True)
    t = norm(text)
    f = f"{cache}/{hashlib.md5((VOICE + LENGTH + t).encode()).hexdigest()}.wav"
    if not os.path.exists(f):
        subprocess.run(["python3", "-m", "piper", "-m", VOICE, "-f", f + ".tmp", "--length-scale", LENGTH, "--sentence-silence", "0.38"],
                       input=t.encode(), check=True, capture_output=True)
        os.replace(f + ".tmp", f)
    return f

def dur(f):
    with wave.open(f) as w: return w.getnframes() / w.getframerate()
