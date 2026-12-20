"""Prepare the chosen score: candidate B ("Bamboo Shadow") aligned by trimming its 2.60 s leading silence.
Writes film/music/candB-Bamboo-Shadow.wav (renamed take) and film/music/score.wav (aligned bed used by assemble.py)."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import assets  # noqa: E402

M = Path(__file__).resolve().parent.parent / "music"
src = M / "candB-1.wav"
dst_named = M / "candB-Bamboo-Shadow.wav"
if src.exists() and not dst_named.exists():
    src.rename(dst_named)
LEAD = 2.60
score = M / "score.wav"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{LEAD:.3f}", "-i", str(dst_named), "-map", "0:a:0",
                "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(score)], check=True)
r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(score)], capture_output=True, text=True)
print(json.dumps({"score": str(score), "lead_trim_s": LEAD, "duration_s": float(r.stdout.strip()), "bytes": score.stat().st_size,
                  "audio_md5": assets.audio_hash(score)}))
