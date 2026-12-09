"""Scratch checks for assemble_v5 (brief v5edl)."""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "runs", "ink", "tools"))
import assemble_v5 as A

# 1) all three EDLs validate, sum 60
for v in ("v5a", "v5b", "v5c"):
    edl, _ = A.load_edl(os.path.join(ROOT, "runs/ink/edl-%s.json" % v))
    entries = A.validate_edl(edl)
    total = round(sum(s["_tl_dur"] for s in entries), 3)
    print(v, "entries", len(entries), "total", total, "snap times", A.snapshot_times(entries))
    assert abs(total - 60.0) <= 0.05
    cues = A.subtitle_cues(entries)
    print("  subtitle cues:", [(round(a,1), round(b,1)) for _, a, b, _ in cues])

# 2) bad EDL is rejected
bad = {"version": "x", "notes": "", "music_cue": "", "shots": [
    {"beat": "b01", "src": "x.mp4", "in": 0, "out": 4, "speed": 1.0,
     "transition": "cut", "transition_dur": 0, "subtitle": True}]}
try:
    A.validate_edl(bad); raise SystemExit("BAD EDL ACCEPTED")
except ValueError as ex:
    print("bad EDL rejected:", str(ex)[:120])

# 3) still push-in segment path (forced)
A.resolve_source = lambda entry, log: (os.path.join(ROOT, "panels", "ink", "b01.png"), "still")
entry = {"beat": "b01", "src": "still-test", "in": 0.0, "out": 1.0, "speed": 1.0, "_tl_dur": 1.0}
rel = A.make_segment(entry, [])
p = os.path.join(ROOT, "runs/ink", rel)
print("still segment:", rel, "exists", os.path.exists(p), "dur", A.probe_duration(p))
assert os.path.exists(p) and abs(A.probe_duration(p) - 1.0) < 0.2
print("ALL OK")
