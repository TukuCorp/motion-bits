"""Assemble one v5 teaser version from an EDL (runs/ink/edl-v5{a,b,c}.json).

Brief v5edl (DEC-008, PHASE-05 TASK-05-06): three 60 s versions from one
shared shot pool, differing by edit inside the beat slots. Score,
subtitles and beat slot times (beats.json) are kept; versions differ in
source take, in/out points, speed, transitions and subtitle flags.

EDL schema (per version):
    {"version": "v5a", "notes": "...", "music_cue": "...",
     "shots": [{"beat": "b01",
                "src": "runs/ink/shots/b01.v5.mp4" | Flow take | fallback,
                "in": 0.0, "out": 4.0,          # source seconds
                "speed": 1.0,                   # source s per timeline s
                "transition": "cut" | "ink_bleed" | "fade_black",
                "transition_dur": 0.0,          # timeline s, into this shot
                "subtitle": true}]}
Timeline duration of an entry = (out - in) / speed. Entries tile the
60 s timeline; each beat's entries must sum to its beats.json slot.
The transition of an entry overlays the first transition_dur seconds
of its timeline window (first entry: must be cut/0). A subtitle cue is
shown only when its midpoint falls in a subtitle-enabled entry, on top
of the v4 exclusions (no cues overlapping 33-45 s or 55-60 s).

assemble(edl_path, out_mp4) -> {"duration", "shots", "gate", ...}:
  1. validate the EDL against beats.json slots;
  2. prepare one trimmed/speed-adjusted segment per entry with ffmpeg
     (lanczos to 1920x1080@30), cached under assets/v5/segments/ by
     content key, so shared shots are prepared once across versions;
     a missing shot falls back to the v4 shot, then to the panel still
     with a slow push-in, and every fallback is logged;
  3. generate the HyperFrames composition (slot videos + transition
     overlays + v4 subtitles/title/score, reusing build_spine.py's
     helpers without modifying it) and write it as index.html,
     restoring the previous index.html afterwards;
  4. render with the HyperFrames CLI, then run motion_gate.py --tier A.

With check_only=True (CLI --check-only) step 4 is replaced by
`npm run check` plus snapshots at 4 timestamps; no video is rendered.

CLI (run from productions/tuong-gioi-storyboard/):
  python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5a.json \
      --out runs/ink/tuong-gioi-ink-v5a.mp4 [--check-only]
"""
import argparse
import hashlib
import html as html_lib
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # runs/ink
TOOLS = os.path.dirname(os.path.abspath(__file__))
SB = os.path.abspath(os.path.join(HERE, "..", ".."))                # storyboard root
ASSETS = os.path.join(HERE, "assets")
SEG_DIR = os.path.join(ASSETS, "v5", "segments")
W, H, FPS = 1920, 1080, 30
TRANSITIONS = ("cut", "ink_bleed", "fade_black")
TOTAL = 60.0

sys.path.insert(0, HERE)
import build_spine  # beat_range, still_for (read-only reuse)

_dur_cache = {}


def _resolve(path):
    """EDL-side paths are relative to the storyboard root; accept cwd/abs too."""
    if os.path.isabs(path) and os.path.exists(path):
        return path
    for base in (os.getcwd(), SB):
        cand = os.path.join(base, path)
        if os.path.exists(cand):
            return cand
    return os.path.join(SB, path)


def beat_slots():
    with open(os.path.join(SB, "beats.json"), encoding="utf-8") as f:
        data = json.load(f)
    return [(b["id"],) + build_spine.beat_range(b["t"]) for b in data["beats"]]


def load_edl(edl_path):
    path = _resolve(edl_path)
    with open(path, encoding="utf-8") as f:
        edl = json.load(f)
    return edl, path


def entry_dur(s):
    return (float(s["out"]) - float(s["in"])) / float(s["speed"])


def validate_edl(edl):
    """Return entries enriched with _tl_start/_tl_dur, or raise ValueError listing all problems."""
    problems = []
    for key in ("version", "notes", "shots", "music_cue"):
        if key not in edl:
            problems.append("missing top-level %r" % key)
    slots = beat_slots()
    slot_dur = {bid: end - start for bid, start, end in slots}
    order = [bid for bid, _, _ in slots]
    shots = edl.get("shots") or []
    if not shots:
        problems.append("shots list is empty")
    groups = {}
    seen_order = []
    for i, s in enumerate(shots):
        tag = "shots[%d] (%s)" % (i, s.get("beat", "?"))
        for key in ("beat", "src", "in", "out", "speed", "transition", "transition_dur", "subtitle"):
            if key not in s:
                problems.append("%s: missing %r" % (tag, key))
        if s.get("beat") not in slot_dur:
            problems.append("%s: unknown beat" % tag)
            continue
        if s["beat"] not in seen_order:
            seen_order.append(s["beat"])
        try:
            if float(s["speed"]) <= 0:
                problems.append("%s: speed must be > 0" % tag)
            if not float(s["in"]) < float(s["out"]):
                problems.append("%s: in must be < out" % tag)
        except (TypeError, ValueError):
            problems.append("%s: in/out/speed not numeric" % tag)
            continue
        if s.get("transition") not in TRANSITIONS:
            problems.append("%s: transition must be one of %s" % (tag, TRANSITIONS))
        td = float(s.get("transition_dur") or 0.0)
        if td < 0:
            problems.append("%s: transition_dur < 0" % tag)
        if s.get("transition") == "cut" and td > 0:
            problems.append("%s: cut transition with transition_dur > 0" % tag)
        if not isinstance(s.get("subtitle"), bool):
            problems.append("%s: subtitle must be true/false" % tag)
        dur = entry_dur(s)
        if td > dur + 1e-6:
            problems.append("%s: transition_dur exceeds entry duration" % tag)
        s["_tl_dur"] = round(dur, 3)
        groups[s["beat"]] = groups.get(s["beat"], 0.0) + dur
    if seen_order != order:
        problems.append("beats must appear once each, in beats.json order (got %s)" % seen_order)
    for bid, dur in slot_dur.items():
        got = groups.get(bid, 0.0)
        if abs(got - dur) > 0.02:
            problems.append("beat %s sums to %.3fs, slot is %.3fs" % (bid, got, dur))
    total = sum(s.get("_tl_dur", 0.0) for s in shots)
    if abs(total - TOTAL) > 0.05:
        problems.append("total %.3fs != 60.0 +- 0.05" % total)
    if shots and not (shots[0].get("transition") == "cut" and float(shots[0].get("transition_dur") or 0) == 0):
        problems.append("first shot must start with cut/0 (nothing precedes it)")
    if problems:
        raise ValueError("; ".join(problems))
    t = 0.0
    for s in shots:
        s["_tl_start"] = round(t, 3)
        t += s["_tl_dur"]
    return shots


def probe_duration(path):
    if path not in _dur_cache:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "json", path], capture_output=True, text=True)
        try:
            _dur_cache[path] = float(json.loads(r.stdout)["format"]["duration"])
        except Exception:
            _dur_cache[path] = None
    return _dur_cache[path]


def resolve_source(entry, log):
    """Primary src -> v4 shot -> panel still. Logs every fallback."""
    beat = entry["beat"]
    primary = _resolve(entry["src"])
    if os.path.exists(primary):
        return primary, "src"
    v4 = os.path.join(HERE, "shots", beat + ".mp4")
    if os.path.exists(v4):
        log.append("FALLBACK %s: %s missing -> v4 shot %s" % (beat, entry["src"], v4))
        return v4, "v4"
    panel = os.path.join(SB, "panels", "ink", beat + ".png")
    if os.path.exists(panel):
        log.append("FALLBACK %s: %s and v4 shot missing -> panel still %s (push-in)" % (beat, entry["src"], panel))
        return panel, "still"
    with open(os.path.join(SB, "beats.json"), encoding="utf-8") as f:
        beatinfo = next(b for b in json.load(f)["beats"] if b["id"] == beat)
    src, _kind = build_spine.still_for(beatinfo)
    log.append("FALLBACK %s: %s missing -> ref still %s (push-in)" % (beat, entry["src"], src))
    return src, "still"


def _segment_key(resolved, entry):
    st = os.stat(resolved)
    raw = "|".join([resolved, str(st.st_size), str(st.st_mtime_ns), entry["src"],
                    repr(entry["in"]), repr(entry["out"]), repr(entry["speed"]),
                    repr(entry["_tl_dur"])])
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:16]


def _ffmpeg(cmd, log, what):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("%s failed:\n%s" % (what, (r.stderr or r.stdout)[-2000:]))


def make_segment(entry, log):
    """One entry -> assets/v5/segments/<key>.mp4 (1920x1080@30, no audio). Returns html rel path."""
    os.makedirs(SEG_DIR, exist_ok=True)
    resolved, kind = resolve_source(entry, log)
    key = _segment_key(resolved, entry)
    dst = os.path.join(SEG_DIR, key + ".mp4")
    rel = "assets/v5/segments/%s.mp4" % key
    if os.path.exists(dst):
        return rel
    tl = entry["_tl_dur"]
    tmp = dst + ".tmp.mp4"
    if kind == "still":
        frames = max(1, int(round(tl * FPS)))
        vf = ("zoompan=z='1+0.07*on/%d':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
              "d=%d:s=%dx%d:fps=%d,format=yuv420p" % (frames, frames, W, H, FPS))
        _ffmpeg(["ffmpeg", "-y", "-i", resolved, "-vf", vf, "-frames:v", str(frames),
                 "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", tmp],
                log, "still segment for %s" % entry["beat"])
    else:
        src_dur = probe_duration(resolved)
        if src_dur is not None and float(entry["out"]) > src_dur + 0.05:
            log.append("WARN %s: span to %.2fs exceeds source %.2fs (%s); last frame held"
                       % (entry["beat"], float(entry["out"]), src_dur, resolved))
        vf = ("trim=start=%s:end=%s,setpts=PTS-STARTPTS,setpts=PTS/%s,fps=%d,"
              "scale=%d:%d:flags=lanczos,setsar=1,format=yuv420p,"
              "tpad=stop_mode=clone:stop_duration=%s,trim=end=%s,setpts=PTS-STARTPTS"
              % (entry["in"], entry["out"], entry["speed"], FPS, W, H, tl, tl))
        _ffmpeg(["ffmpeg", "-y", "-i", resolved, "-vf", vf, "-an",
                 "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), tmp],
                log, "segment for %s" % entry["beat"])
    os.replace(tmp, dst)
    return rel


def subtitle_cues(meets):
    """v4 cues (build_spine exclusions kept), gated by per-entry subtitle flags (cue midpoint)."""
    enabled = [(s["_tl_start"], s["_tl_start"] + s["_tl_dur"]) for s in meets if s["subtitle"]]
    cues = []
    path = os.path.join(SB, "subtitles", "subs.json")
    if not os.path.exists(path):
        return cues
    with open(path, encoding="utf-8") as f:
        subs = json.load(f)
    for i, s in enumerate(subs.get("slots", [])):
        a, b = float(s["start"]), float(s["end"])
        if b <= 33 or a >= 45:
            if a < 55 and b > 45:
                b = min(b, 55.0)
        if not (b <= 33 or (45 <= a and b <= 55)):
            continue  # v4 exclusion window 33-45 / 55-60 (build_spine rule)
        mid = (a + b) / 2.0
        if not any(x <= mid < y for x, y in enabled):
            continue
        cues.append((i, a, b, s.get("vi") or ""))
    return cues


def build_html(edl, entries, seg_rels):
    """HyperFrames composition for this version; skeleton mirrors build_spine.py."""
    slot_html, trans_html, tweens = [], [], []
    for i, (s, rel) in enumerate(zip(entries, seg_rels)):
        sid = "slot-%s-%d-%s" % (edl["version"], i, s["beat"])
        slot_html.append(
            '      <video id="%s" class="clip" data-start="%g" data-duration="%g" '
            'data-track-index="0" src="%s" muted playsinline></video>'
            % (sid, s["_tl_start"], s["_tl_dur"], rel))
        td = float(s["transition_dur"])
        if s["transition"] == "cut" or td <= 0:
            continue
        tid = "trans-%s-%d" % (edl["version"], i)
        if s["transition"] == "fade_black":
            trans_html.append(
                '      <div id="%s" class="clip trans-black" data-start="%g" data-duration="%g" '
                'data-track-index="4" data-layout-allow-overlap></div>'
                % (tid, s["_tl_start"], td))
            tweens.append('    tl.fromTo("#%s", { opacity: 0 }, { opacity: 1, duration: %g, ease: "power1.in" }, %g);'
                          % (tid, td / 2.0, s["_tl_start"]))
            tweens.append('    tl.to("#%s", { opacity: 0, duration: %g, ease: "power1.out" }, %g);'
                          % (tid, td / 2.0, s["_tl_start"] + td / 2.0))
        elif s["transition"] == "ink_bleed":
            trans_html.append(
                '      <div id="%s" class="clip" data-start="%g" data-duration="%g" '
                'data-track-index="4" data-layout-allow-overlap><div class="ink-core"></div></div>'
                % (tid, s["_tl_start"], td))
            mid_in = td * 0.45
            tweens.append('    tl.fromTo("#%s .ink-core", { opacity: 0, scale: 0.55 }, { opacity: 0.92, scale: 1.0, duration: %g, ease: "power2.in" }, %g);'
                          % (tid, mid_in, s["_tl_start"]))
            tweens.append('    tl.to("#%s .ink-core", { opacity: 0, scale: 1.25, duration: %g, ease: "power2.out" }, %g);'
                          % (tid, td - mid_in, s["_tl_start"] + mid_in))

    sub_html = []
    for i, a, b, text in subtitle_cues(entries):
        body = html_lib.escape(text).replace("\n", "<br>")
        sub_html.append(
            '        <div id="scrim-%d" class="clip sub-scrim" data-start="%g" '
            'data-duration="%g" data-track-index="3" data-layout-allow-overlap></div>' % (i, a, b - a))
        sub_html.append('        <div id="sub-%d" class="clip sub" data-start="%g" data-duration="%g">%s</div>'
                        % (i, a, b - a, body))
        fade = min(0.25, max(0.01, (b - a) / 4.0))
        tweens.append('    tl.fromTo("#scrim-%d", { opacity: 0 }, { opacity: 1, duration: %g, ease: "power2.out" }, %g);'
                      % (i, fade, a))
        tweens.append('    tl.to("#scrim-%d", { opacity: 0, duration: %g, ease: "power2.in" }, %g);'
                      % (i, fade, b - fade))

    score_src = os.path.join(SB, "runs", "score", "score-ink.wav")
    score_dst = os.path.join(ASSETS, "score-ink.wav")
    if os.path.exists(score_src):
        shutil.copyfile(score_src, score_dst)
    if os.path.exists(score_dst):
        audio_html = ('    <audio id="score" data-start="0" data-duration="60" '
                      'src="assets/score-ink.wav"></audio>')
    else:
        audio_html = "    <!-- score-ink.wav not built yet -->"

    html = """<!doctype html>
<html lang="vi">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {
        font-family: "Playball";
        src: url("assets/fonts/Playball.ttf") format("truetype");
        font-weight: 400;
      }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1920px; height: 1080px; overflow: hidden; background: #000; }
      #root { position: relative; width: 1920px; height: 1080px; overflow: hidden; font-family: "Playball", cursive; }
      .slot { position: absolute; inset: 0; overflow: hidden; }
      .slot img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
      video.clip { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
      #subs { position: absolute; inset: 0; pointer-events: none; }
      .sub-scrim {
        position: absolute; left: 0; right: 0; bottom: 0; height: 18%;
        background: linear-gradient(to top, rgba(0,0,0,0.62) 0%, rgba(0,0,0,0.58) 55%, rgba(0,0,0,0.35) 80%, rgba(0,0,0,0) 100%);
      }
      .sub {
        position: absolute; left: 10%; right: 10%; bottom: 7%;
        text-align: center; color: #ffffff; font-size: 40px; line-height: 1.25;
        text-shadow: 0 2px 10px rgba(0,0,0,0.95), 0 0 4px rgba(0,0,0,0.9), 0 1px 3px rgba(0,0,0,0.95);
        -webkit-text-stroke: 1.5px rgba(0,0,0,0.85);
      }
      .trans-black { position: absolute; inset: 0; background: #000; opacity: 0; }
      .ink-core {
        position: absolute; inset: -8%; opacity: 0;
        background:
          radial-gradient(ellipse 42% 34% at 30% 38%, rgba(0,0,0,0.95) 0%, rgba(0,0,0,0) 70%),
          radial-gradient(ellipse 38% 30% at 62% 55%, rgba(0,0,0,0.92) 0%, rgba(0,0,0,0) 70%),
          radial-gradient(ellipse 30% 26% at 44% 72%, rgba(0,0,0,0.9) 0%, rgba(0,0,0,0) 70%),
          radial-gradient(ellipse 26% 22% at 78% 32%, rgba(0,0,0,0.88) 0%, rgba(0,0,0,0) 70%);
      }
      #title-card { position: absolute; inset: 0; background: transparent; }
      #title-block { position: absolute; left: 8.5%; top: 24%; width: 70%; }
      #title-rule { width: 112px; height: 3px; background: #0f6f5d; margin-bottom: 26px; }
      #title-main { width: max-content; color: #101314; font-size: 132px; line-height: 1.04; letter-spacing: 0.01em;
        text-shadow: 0 1px 26px rgba(244,242,235,0.9), 0 0 56px rgba(244,242,235,0.6); }
      #title-sub { width: max-content; color: #0b6857; font-size: 46px; letter-spacing: 0.34em; margin-top: 22px;
        font-family: "Segoe UI", "Noto Sans", sans-serif; font-weight: 600;
        text-shadow: 0 1px 12px rgba(244,242,235,0.85); }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="60" data-width="1920" data-height="1080">
__SLOTS__
__TRANS__
      <div id="subs" data-track-index="3" data-track-kind="captions">
__SUBS__
      </div>
      <div id="title-card" class="clip" data-start="55" data-duration="5" data-track-index="2">
        <div id="title-block">
          <div id="title-rule"></div>
          <div id="title-main">TƯỞNG GIỚI</div>
          <div id="title-sub">ĐỨA CON TRỞ VỀ</div>
        </div>
      </div>
__AUDIO__
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true });
__TWEENS__
      tl.fromTo("#title-rule", { scaleX: 0, opacity: 0 }, { scaleX: 1, opacity: 1, duration: 0.55, ease: "power2.out", transformOrigin: "0% 50%" }, 55.0);
      tl.fromTo("#title-main", { clipPath: "inset(0% 100% 0% 0%)", filter: "blur(3px)" }, { clipPath: "inset(0% 0% 0% 0%)", filter: "blur(0px)", duration: 1.35, ease: "power2.inOut" }, 55.05);
      tl.fromTo("#title-sub", { clipPath: "inset(0% 100% 0% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: 1.05, ease: "power2.inOut" }, 55.45);
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
    html = html.replace("__SLOTS__", "\n".join(slot_html))
    html = html.replace("__TRANS__", "\n".join(trans_html))
    html = html.replace("__SUBS__", "\n".join(sub_html) if sub_html else "        <!-- no subtitle cues for this version -->")
    html = html.replace("__AUDIO__", audio_html)
    html = html.replace("__TWEENS__", "\n".join(tweens))
    return html


def snapshot_times(entries):
    """4 timestamps: inside b01/b05/b07/b11, clear of transition overlays and entry joins."""
    slots = {bid: (start, end) for bid, start, end in beat_slots()}
    trans = [(s["_tl_start"], s["_tl_start"] + float(s["transition_dur"]))
             for s in entries if s["transition"] != "cut" and float(s["transition_dur"]) > 0]
    joins = {round(s["_tl_start"], 3) for s in entries}
    times = []
    for bid in ("b01", "b05", "b07", "b11"):
        start, end = slots[bid]
        t = start + (end - start) * 0.62
        for a, b in trans:
            if a - 0.2 <= t < b + 0.3:
                t = b + 0.35
        while round(t, 3) in joins:
            t += 0.11
        times.append(round(min(t, end - 0.3), 2))
    return times


def _run(cmd, cwd, label):
    exe = shutil.which(cmd[0]) or cmd[0]
    r = subprocess.run([exe] + cmd[1:], cwd=cwd, capture_output=True, text=True)
    out = (r.stdout or "") + (r.stderr or "")
    if r.returncode != 0:
        raise RuntimeError("%s failed (exit %d):\n%s" % (label, r.returncode, out[-3000:]))
    return out


def _out_path(out_mp4):
    if os.path.isabs(out_mp4):
        return out_mp4
    cand = _resolve(out_mp4)
    return cand


def assemble(edl_path: str, out_mp4: str = None, check_only: bool = False) -> dict:
    """Render one EDL version (or, check_only=True, check + snapshot it). Returns {duration, shots, gate, ...}."""
    edl, _ = load_edl(edl_path)
    entries = validate_edl(edl)
    log = []
    seg_rels = []
    for s in entries:
        seg_rels.append(make_segment(s, log))
    html_text = build_html(edl, entries, seg_rels)

    index_path = os.path.join(HERE, "index.html")
    backup = None
    if os.path.exists(index_path):
        with open(index_path, "rb") as f:
            backup = f.read()
    result = {"version": edl["version"], "duration": round(sum(s["_tl_dur"] for s in entries), 3),
              "shots": len(entries), "gate": None, "fallbacks": log, "check_only": check_only}
    try:
        with open(index_path, "w", encoding="utf-8") as f:
            f.write(html_text)
        if check_only:
            _run(["npm", "run", "check"], HERE, "npm run check")
            result["check_pass"] = True
            times = snapshot_times(entries)
            snap_dir = os.path.join(HERE, "snapshots-v5", edl["version"])
            os.makedirs(snap_dir, exist_ok=True)
            out = _run(["npx", "--yes", "hyperframes@0.10.23", "snapshot",
                        "--at", ",".join(str(t) for t in times),
                        "--no-end", "--keep", "-o", snap_dir, "--json"],
                       HERE, "hyperframes snapshot")
            snaps = sorted(os.path.join(snap_dir, f) for f in os.listdir(snap_dir) if f.endswith(".png"))
            result["snapshot_times"] = times
            result["snapshots"] = [os.path.relpath(p, SB).replace(os.sep, "/") for p in snaps]
            result["gate"] = {"skipped": "check-only: full render + motion_gate run by the caller"}
            return result
        if not out_mp4:
            raise ValueError("out_mp4 is required unless check_only")
        out_abs = _out_path(out_mp4)
        os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)
        _run(["npx", "--yes", "hyperframes@0.10.23", "render", "-o", out_abs, "--quality", "looks"],
             HERE, "hyperframes render")
        dur = probe_duration(out_abs)
        gate_path = os.path.join(SB, "runs", "tools", "motion_gate.py")
        exe = sys.executable or "python"
        r = subprocess.run([exe, "-X", "utf8", gate_path, out_abs, "--tier", "A", "--json"],
                           capture_output=True, text=True)
        try:
            gate = json.loads((r.stdout or "").strip().splitlines()[-1])
        except Exception:
            gate = {"raw": (r.stdout or "")[-500:], "stderr": (r.stderr or "")[-500:],
                    "exit": r.returncode}
        result.update({"duration": dur, "gate": gate, "out": os.path.relpath(out_abs, SB).replace(os.sep, "/")})
        return result
    finally:
        if backup is not None:
            with open(index_path, "wb") as f:
                f.write(backup)
        elif os.path.exists(index_path):
            os.remove(index_path)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Assemble one v5 teaser version from an EDL.")
    ap.add_argument("--edl", required=True, help="runs/ink/edl-v5a.json")
    ap.add_argument("--out", default=None, help="runs/ink/tuong-gioi-ink-v5a.mp4 (not needed with --check-only)")
    ap.add_argument("--check-only", action="store_true",
                    help="build composition, npm run check + snapshots; do not render")
    args = ap.parse_args(argv)
    result = assemble(args.edl, args.out, check_only=args.check_only)
    for line in result.get("fallbacks", []):
        print(line, file=sys.stderr)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
