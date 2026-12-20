"""Assemble film B (lane stfb) from film/edl.json. One ffmpeg render at a time.

Usage (from productions/son-thuy/b-elemental):
  python -X utf8 film/assemble.py --test
      Build a test cut from the cuts whose sources already exist (stills + pilot),
      re-timed to start at 0, into film/_test/pilot_test.mp4 (no audio).
  python -X utf8 film/assemble.py --out film/final.mp4 --audio film/audio/mix.wav
      Full build; needs every take file listed in takes.json.

What it does per cut (frame-exact at 24 fps, 1.00x):
  take  : fps=24, trim by source frame index, Lanczos scale to 1920*crop, crop the
          1920x1080 window at `focus`, light unsharp, one shared colour pass (eq).
  still : slow push from `crop` to `crop_to` around `focus` (zoompan on a Lanczos
          upscale), light unsharp.
  then  : ffv1 intermediates -> concat -> overlay title/caption PNGs (PIL, Segoe UI
          for Vietnamese diacritics) at their edl.json times -> H.264 + AAC mux.
Veo's own mark is left untouched (no crop-out, no painting over).
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ROOT = HERE.parent.parent.parent.parent  # repo root (motion-bits)

FPS = 24
W, H = 1920, 1080
STILL_CANVAS = (2304, 1296)  # 1.2x oversize for the slow push

# One colour pass for every take (pilot 720p and new 1080p takes match). Light touch.
TAKE_EQ = "eq=contrast=1.03:saturation=1.04:gamma=0.99"
TAKE_SHARPEN = "unsharp=5:5:0.50:5:5:0.0"
STILL_SHARPEN = "unsharp=5:5:0.45:5:5:0.0"

TITLE_FONT = ("segoeuib.ttf", "arialbd.ttf", "tahomabd.ttf")
CAPTION_FONT = ("segoeuib.ttf", "arialbd.ttf", "tahomabd.ttf")
CREAM = (244, 232, 208, 255)
SHADOW = (12, 16, 18, 190)
STROKE = (20, 26, 28, 235)
ACCENT = (214, 164, 96, 255)


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
    if r.returncode != 0:
        raise SystemExit(f"ffmpeg failed ({r.returncode}):\n  {' '.join(map(str, cmd))}\n{r.stderr[-2500:]}")
    return r


def ffprobe_frames(path):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
             "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(path)])
    return int(r.stdout.strip().split(",")[0])


def ffprobe_duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return float(r.stdout.strip())


def load_font(names, size):
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            continue
    return ImageFont.load_default()


def tracked_text(d, xy_center, text, fnt, fill, tracking=0.0, stroke=0):
    """Draw text centred at xy_center with optional letter tracking and stroke."""
    widths = [d.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = xy_center[0] - total / 2
    y = xy_center[1]
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=STROKE)
        x += w + tracking


def make_overlay_pngs(edl, build_dir):
    """One transparent 1920x1080 PNG per title / caption text (Vietnamese diacritics via Segoe UI)."""
    overlays = {}
    title = edl["title"]
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f_title = load_font(TITLE_FONT, 92)
    cy = 170
    # soft shadow, then cream title with dark stroke, thin accent rules
    tracked_text(d, (W // 2 + 4, cy + 5), title["text"], f_title, SHADOW, tracking=5.0, stroke=0)
    tracked_text(d, (W // 2, cy), title["text"], f_title, CREAM, tracking=5.0, stroke=5)
    rule_w = 520
    d.rectangle([W // 2 - rule_w // 2, cy + 122, W // 2 + rule_w // 2, cy + 126], fill=ACCENT)
    im.save(build_dir / "ov_title.png")
    overlays["title"] = {"png": build_dir / "ov_title.png", "text": title["text"]}

    for c in edl.get("captions", []):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        f_cap = load_font(CAPTION_FONT, 54)
        base_y = 946
        tracked_text(d, (W // 2 + 3, base_y + 4), c["text"], f_cap, SHADOW, tracking=1.2, stroke=0)
        tracked_text(d, (W // 2, base_y), c["text"], f_cap, CREAM, tracking=1.2, stroke=4)
        png = build_dir / f"ov_{c['id']}.png"
        im.save(png)
        overlays[c["id"]] = {"png": png, "text": c["text"], "anchor": c.get("on_cut")}
    return overlays


def take_source(tk):
    if tk["role"] == "pilot":
        return ROOT / tk["take_file"]
    return BASE / tk["take_file"]


def render_take_segment(cut, src, out_path):
    dur_f = cut["dur_f"]
    a = round(cut["src_in"] * FPS)
    b = a + dur_f
    crop = max(cut["crop"], cut["crop_to"])
    w2 = int(round(W * crop / 2) * 2)
    h2 = int(round(H * crop / 2) * 2)
    fx, fy = cut["focus"]
    cx = int(round((w2 - W) * fx))
    cy = int(round((h2 - H) * fy))
    vf = (
        f"fps={FPS},trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,"
        f"scale={w2}:{h2}:flags=lanczos+accurate_rnd+full_chroma_int,setsar=1,"
        f"crop={W}:{H}:{cx}:{cy},{TAKE_EQ},{TAKE_SHARPEN},format=yuv420p"
    )
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(src), "-vf", vf,
         "-frames:v", str(dur_f), "-an", "-c:v", "ffv1", "-level", "3", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(out_path)])
    return {"src_frame_in": a, "src_frame_out": b, "crop": crop, "window": [w2, h2], "xy": [cx, cy]}


def render_still_segment(cut, src, out_path):
    dur_f = cut["dur_f"]
    c0, c1 = cut["crop"], cut["crop_to"]
    fx, fy = cut["focus"]
    n1 = max(dur_f - 1, 1)
    cw, ch = STILL_CANVAS
    z = f"'{c0}+({c1}-{c0})*on/{n1}'"
    vf = (
        f"scale={cw}:{ch}:flags=lanczos,setsar=1,"
        f"zoompan=z={z}:x='{fx}*(iw-iw/zoom)':y='{fy}*(ih-ih/zoom)':d=1:s={W}x{H}:fps={FPS},"
        f"{STILL_SHARPEN},format=yuv420p"
    )
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-loop", "1", "-framerate", str(FPS), "-i", str(src),
         "-vf", vf, "-frames:v", str(dur_f), "-an", "-c:v", "ffv1", "-level", "3",
         "-pix_fmt", "yuv420p", "-r", str(FPS), str(out_path)])
    return {"crop": [c0, c1], "focus": [fx, fy]}


def build(args):
    edl = json.loads((HERE / "edl.json").read_text(encoding="utf-8"))
    takes = json.loads((HERE / "takes.json").read_text(encoding="utf-8"))
    take_by_id = {t["id"]: t for t in takes["takes"]}
    cuts = edl["cuts"]
    build_dir = HERE / "_build_test" if args.test else HERE / "_build"
    if build_dir.exists():
        shutil.rmtree(build_dir)
    build_dir.mkdir(parents=True)

    # ---- which cuts are included, and their timeline start in this build ----
    plan = []
    missing = []
    t = 0.0
    for c in cuts:
        if c["kind"] == "still":
            src = BASE / c["still"]
        else:
            src = take_source(take_by_id[c["take"]])
        if args.test and not src.exists():
            missing.append((c["id"], c["take"], src))
            continue
        if not src.exists():
            raise SystemExit(f"missing source for {c['id']}: {src}\n(use --test to build only available cuts)")
        plan.append({"cut": c, "src": src, "start": t, "dur": c["dur"]})
        t += c["dur"]
    total = t
    if not plan:
        raise SystemExit("no cuts to render")
    if args.test:
        print(f"TEST build: {len(plan)} of {len(cuts)} cuts available, {total:.3f} s "
              f"(skipped: {', '.join(m[0] for m in missing)})")
    else:
        print(f"FULL build: {len(plan)} cuts, {total:.3f} s")

    # ---- overlays (PNG rendered in code, Vietnamese diacritics) ----
    overlays = make_overlay_pngs(edl, build_dir)
    cut_start_in_build = {p["cut"]["id"]: p["start"] for p in plan}
    overlay_events = []  # (png, t0, t1, label)
    for p in plan:
        c = p["cut"]
        if c["kind"] == "still" and c["id"] == cuts[0]["id"]:
            ti = edl["title"]
            # title times in the EDL are relative to the first cut (which starts at 0)
            off0 = ti["start"] - cuts[0]["start"]
            off1 = ti["end"] - cuts[0]["start"]
            overlay_events.append((overlays["title"]["png"], p["start"] + off0, p["start"] + off1, "title"))
    for cap in edl.get("captions", []):
        anchor = cap.get("on_cut")
        if anchor not in cut_start_in_build:
            continue
        a = next(p for p in plan if p["cut"]["id"] == anchor)["cut"]
        off0 = cap["start"] - a["start"]
        off1 = cap["end"] - a["start"]
        t0, t1 = cut_start_in_build[anchor] + off0, cut_start_in_build[anchor] + off1
        t1 = min(t1, total)
        if t0 < total:
            overlay_events.append((overlays[cap["id"]]["png"], t0, t1, cap["id"]))
    overlay_events.sort(key=lambda e: e[1])

    # ---- render every segment (ffv1, frame-exact) ----
    seg_paths = []
    for i, p in enumerate(plan):
        c = p["cut"]
        seg = build_dir / f"seg_{i:02d}_{c['id']}.mkv"
        if c["kind"] == "take":
            info = render_take_segment(c, p["src"], seg)
        else:
            info = render_still_segment(c, p["src"], seg)
        got = ffprobe_frames(seg)
        if got != c["dur_f"]:
            raise SystemExit(f"{c['id']}: segment has {got} frames, expected {c['dur_f']}")
        p["info"] = info
        seg_paths.append(seg)
        print(f"  {c['id']:<4} {p['start']:>7.3f}-{p['start'] + p['dur']:>7.3f}  {c['dur_f']:>3}f  "
              f"{(c['take'] or c['still']):<24} {json.dumps(info, ensure_ascii=False)}")

    # ---- concat (same codec, stream copy) ----
    lst = build_dir / "concat.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in seg_paths), encoding="utf-8")
    combined = build_dir / "combined.mkv"
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
         "-c", "copy", str(combined)])
    got_total = ffprobe_frames(combined)
    want_total = sum(p["cut"]["dur_f"] for p in plan)
    if got_total != want_total:
        raise SystemExit(f"combined has {got_total} frames, expected {want_total}")

    # ---- final pass: overlays + encode (+ audio) ----
    out = Path(args.out).resolve() if args.out else (HERE / "_test" / "pilot_test.mp4" if args.test else HERE / "final.mp4")
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(combined)]
    for png, t0, t1, label in overlay_events:
        cmd += ["-i", str(png)]
    audio = Path(args.audio).resolve() if args.audio else None
    if audio:
        if not audio.exists():
            raise SystemExit(f"audio mix not found: {audio}")
        cmd += ["-i", str(audio)]
    fc = []
    if overlay_events:
        cur = "0:v"
        for k, (png, t0, t1, label) in enumerate(overlay_events, start=1):
            nxt = f"v{k}"
            fc.append(f"[{cur}][{k}:v]overlay=0:0:enable='between(t,{t0:.4f},{t1:.4f})'[{nxt}]")
            cur = nxt
        fc.append(f"[{cur}]format=yuv420p[vout]")
        cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]"]
    else:
        cmd += ["-map", "0:v"]
    if audio:
        cmd += ["-map", f"{len(overlay_events) + 1}:a"]
    cmd += ["-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", str(args.crf),
            "-pix_fmt", "yuv420p", "-profile:v", "high", "-level", "4.1", "-tune", "animation"]
    if args.maxrate and args.maxrate != "0":
        cmd += ["-maxrate", args.maxrate, "-bufsize", args.bufsize]
    cmd += ["-movflags", "+faststart", "-t", f"{total:.4f}"]
    if audio:
        cmd += ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
    else:
        cmd += ["-an"]
    cmd += [str(out)]
    run(cmd)

    # ---- report ----
    size_mb = out.stat().st_size / 1e6
    vdur = ffprobe_duration(out)
    print(f"wrote {out}  {size_mb:.2f} MB  {vdur:.3f} s  ({want_total} frames)")
    for png, t0, t1, label in overlay_events:
        print(f"  overlay {label:<5} {t0:.3f}-{t1:.3f}  '{next(v['text'] for k, v in overlays.items() if v['png'] == png)}'")
    if size_mb > 48.0:
        print(f"WARNING: {size_mb:.2f} MB > 48 MB limit; raise --crf or re-check")
    return out


def main():
    ap = argparse.ArgumentParser(description="Assemble film B from film/edl.json (lane stfb)")
    ap.add_argument("--test", action="store_true", help="render only cuts whose sources exist (stills + pilot) to film/_test/pilot_test.mp4")
    ap.add_argument("--out", default=None, help="output mp4 (default film/final.mp4, or film/_test/pilot_test.mp4 with --test)")
    ap.add_argument("--audio", default=None, help="final audio mix wav (48 kHz stereo) to mux; none = silent")
    ap.add_argument("--crf", type=int, default=21, help="x264 crf (default 21)")
    ap.add_argument("--maxrate", default="5400k", help="video maxrate cap so final.mp4 stays <= 48 MB (0 = off)")
    ap.add_argument("--bufsize", default="10800k", help="vbv bufsize for the maxrate cap")
    args = ap.parse_args()
    build(args)


if __name__ == "__main__":
    main()
