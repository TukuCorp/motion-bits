#!/usr/bin/env python3
"""Assemble the stfa film from edl.json + takes.json (video), score and SFX cues.

Full film (default):
  python -X utf8 film/assemble.py
  -> film/final.mp4 (1920x1080, 24 fps, H.264 <= 48 MB, AAC 192k, -14 LUFS)

Test on one take (preview of its EDL cuts, no captions/audio):
  python -X utf8 film/assemble.py --takes t04 --out film/cache/preview-t04.mp4

Options:
  --takes t04,t01   only assemble the listed takes (preview)
  --video-only      no score/SFX mix (preview always video-only unless --with-audio)
  --no-captions     skip caption overlays
  --score PATH      default film/audio/score.wav
  --sfx-plan PATH   default film/audio/sfx_plan.json (optional if absent)
  --dry-run         print the ffmpeg plan and exit without rendering
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FILM = Path(__file__).resolve().parent
ROOT = FILM.parents[3]
PACK = ROOT / "productions" / "tuong-gioi-storyboard" / "v11" / "audio" / "sfx"
FPS = 24
OUT_W, OUT_H = 1920, 1080
CACHE = FILM / "cache"

# One shared colour pass + light sharpening for every take after the Lanczos upscale.
SHARPEN = "unsharp=5:5:0.40:5:5:0.0"
GRADE = "eq=contrast=1.04:saturation=1.03:gamma=0.99"
CRF_FULL = "18"
VMAX_PREVIEW = 10000
MAX_FINAL_BYTES = 48 * 1024 * 1024


def run(cmd, capture=True):
    p = subprocess.run(cmd, capture_output=capture, text=not capture)
    if p.returncode != 0:
        err = p.stderr.decode("utf-8", "replace") if isinstance(p.stderr, (bytes, bytearray)) else (p.stderr or "")
        raise RuntimeError(f"command failed ({p.returncode}): {' '.join(str(c) for c in cmd[:14])}\n{err[-3000:]}")
    return p.stdout.decode("utf-8", "replace") if isinstance(p.stdout, (bytes, bytearray)) else (p.stdout or "")


def probe_video(path: Path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0",
               "-show_entries", "stream=width,height,r_frame_rate,nb_frames,duration", "-of", "json", str(path)])
    st = json.loads(out)["streams"][0]
    return int(st["width"]), int(st["height"]), st.get("r_frame_rate", "24/1")


def probe_duration(path: Path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return float(out.strip())


def take_video_path(tid: str, takes_doc) -> Path:
    t = next(x for x in takes_doc["takes"] if x["id"] == tid)
    if t.get("pilot"):
        return (FILM / takes_doc["meta"]["pilot"]["source_video"]).resolve()
    if t.get("video_file"):
        return (FILM / t["video_file"]).resolve()
    return FILM / "takes" / f"{tid}.mp4"


def crop_rect(sw, sh, punch_in, focus):
    p = float(punch_in)
    cw = max(2, int(round(sw / p / 2)) * 2)
    ch = max(2, int(round(sh / p / 2)) * 2)
    cx = int(round(focus[0] * sw - cw / 2))
    cy = int(round(focus[1] * sh - ch / 2))
    cx = max(0, min(sw - cw, cx))
    cy = max(0, min(sh - ch, cy))
    cx -= cx % 2
    cy -= cy % 2
    return cw, ch, cx, cy


def caption_font(size=46):
    for name in ("seguisb.ttf", "segoeuib.ttf", "segoeui.ttf", "arial.ttf"):
        p = Path("C:/Windows/Fonts") / name
        if p.is_file():
            try:
                return ImageFont.truetype(str(p), size)
            except Exception:
                pass
    return ImageFont.load_default()


def make_caption_png(text: str, out: Path):
    """Render a 1920x1080 RGBA overlay with the caption centred low in frame."""
    img = Image.new("RGBA", (OUT_W, OUT_H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fnt = caption_font(46)
    bbox = d.textbbox((0, 0), text, font=fnt, stroke_width=3)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    # keep a 150 px safe margin; wrap to two lines if a future caption is wider
    max_w = OUT_W - 300
    lines = [text]
    if tw > max_w:
        words, cur, lines = text.split(), "", []
        for w in words + [""]:
            trial = (cur + " " + w).strip()
            if w == "":
                lines.append(cur)
            elif d.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                lines.append(cur)
                cur = w
    line_h = 62
    total_h = len(lines) * line_h
    base_y = OUT_H - 118 - total_h
    for i, ln in enumerate(lines):
        bb = d.textbbox((0, 0), ln, font=fnt, stroke_width=3)
        lw, lh = bb[2] - bb[0], bb[3] - bb[1]
        x = (OUT_W - lw) // 2 - bb[0]
        y = base_y + i * line_h - bb[1]
        # soft dark shadow band + hard ink outline, warm ivory fill (readable on amber and teal)
        d.text((x + 3, y + 4), ln, font=fnt, fill=(0, 0, 0, 170), stroke_width=4, stroke_fill=(0, 0, 0, 120))
        d.text((x, y), ln, font=fnt, fill=(246, 236, 214, 255), stroke_width=3, stroke_fill=(10, 16, 20, 235))
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    return out


def build(args):
    takes_doc = json.loads((args.edl_takes if hasattr(args, "edl_takes") else FILM / "takes.json").read_text(encoding="utf-8-sig"))
    edl = json.loads((args.edl_file if hasattr(args, "edl_file") else FILM / "edl.json").read_text(encoding="utf-8-sig"))
    all_cuts = edl["cuts"]
    selected = None
    if args.takes:
        selected = [x.strip() for x in args.takes.split(",") if x.strip()]
    preview = bool(selected)
    cuts = [c for c in all_cuts if c["take"] in selected] if preview else list(all_cuts)
    if not cuts:
        raise SystemExit("no cuts selected")

    # verify take videos exist
    need_takes = []
    for c in cuts:
        if c["take"] not in need_takes:
            need_takes.append(c["take"])
    take_order = [t["id"] for t in takes_doc["takes"] if t["id"] in need_takes]
    missing = []
    paths = {}
    for tid in take_order:
        p = take_video_path(tid, takes_doc)
        paths[tid] = p
        if not p.is_file():
            missing.append(f"{tid}: {p}")
    if missing:
        raise SystemExit("missing take video(s):\n  " + "\n  ".join(missing))

    total_frames = sum(c["duration_frames"] for c in cuts)
    total_s = total_frames / FPS
    out_path = Path(args.out).resolve() if args.out else (
        FILM / "cache" / f"preview-{'-'.join(selected)}.mp4" if preview else FILM / "final.mp4"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # caption timing on the assembled timeline
    cap_plan = []
    use_captions = (not preview or args.captions) and not args.no_captions
    run_bounds, pos = {}, 0
    for c in cuts:
        run_bounds[c["id"]] = (pos, pos + c["duration_frames"])
        pos += c["duration_frames"]
    if use_captions:
        for cap in edl["meta"].get("captions", []):
            sf, ef = cap["start_frame"], cap["end_frame"]
            if sf >= total_frames:
                continue
            ef = min(ef, total_frames)
            cap_plan.append({"cap": cap, "sf": sf, "ef": ef})

    inputs = []
    for tid in take_order:
        inputs += ["-i", str(paths[tid])]
    n_take_inputs = len(take_order)

    sizes = {}
    for i, tid in enumerate(take_order):
        sw, sh, rfps = probe_video(paths[tid])
        sizes[tid] = (sw, sh)

    filters = []
    vlabels = []
    take_idx = {tid: i for i, tid in enumerate(take_order)}
    for k, c in enumerate(cuts):
        si, so = int(c["src_in_frame"]), int(c["src_out_frame"])
        sp = float(c.get("speed", 1.0))
        if sp != 1.0:
            so = si + max(1, int(round(c["duration_frames"] * sp)))
        sw, sh = sizes[c["take"]]
        cw, ch, cx, cy = crop_rect(sw, sh, c["punch_in"], c["crop_focus"])
        chain = [
            f"[{take_idx[c['take']]}:v]trim=start_frame={si}:end_frame={so}",
            "setpts=PTS-STARTPTS",
        ]
        if sp != 1.0:
            chain.append(f"setpts=PTS/{sp}")
        chain += [
            "fps=24",
            f"crop={cw}:{ch}:{cx}:{cy}",
            f"scale={OUT_W}:{OUT_H}:flags=lanczos",
            SHARPEN,
            GRADE,
            "setsar=1",
            "format=yuv420p",
        ]
        lab = f"vc{k}"
        filters.append(",".join(chain) + f"[{lab}]")
        vlabels.append(f"[{lab}]")

    filters.append("".join(vlabels) + f"concat=n={len(vlabels)}:v=1:a=0[vcat]")
    vcur = "vcat"

    # caption inputs (after the take videos)
    audio_input_start = n_take_inputs
    cap_start_idx = len(take_order)
    cap_meta = []
    if cap_plan:
        for j, cp in enumerate(cap_plan):
            png = CACHE / "captions" / f"{cp['cap']['id']}.png"
            make_caption_png(cp["cap"]["text"], png)
            inputs += ["-loop", "1", "-framerate", "24", "-t", f"{total_s:.3f}", "-i", str(png)]
            cp["input_index"] = cap_start_idx + j
            cap_meta.append(cp)
        audio_input_start += len(cap_meta)

    for j, cp in enumerate(cap_meta):
        sf, ef = cp["sf"], cp["ef"]
        fade_d = 0.30
        f_st_in = sf / FPS
        f_st_out = max(f_st_in, (ef - 1) / FPS - fade_d)
        cap_lab = f"cap{j}"
        filters.append(
            f"[{cp['input_index']}:v]format=rgba,fade=t=in:st={f_st_in:.3f}:d={fade_d}:alpha=1,"
            f"fade=t=out:st={f_st_out:.3f}:d={fade_d}:alpha=1[{cap_lab}]"
        )
        vnext = f"vov{j}"
        filters.append(f"[{vcur}][{cap_lab}]overlay=0:0:enable='between(n,{sf},{ef - 1})'[{vnext}]")
        vcur = vnext
    filters.append(f"[{vcur}]format=yuv420p[vout]")

    # audio (full film only, unless --with-audio preview)
    use_audio = (not args.video_only) and (not preview or args.with_audio)
    score_path = Path(args.score).resolve() if args.score else FILM / "audio" / "score.wav"
    sfx_plan_path = Path(args.sfx_plan).resolve() if args.sfx_plan else FILM / "audio" / "sfx_plan.json"
    audio_args = []
    has_audio = False
    if use_audio:
        if not score_path.is_file():
            raise SystemExit(f"score file missing: {score_path} (run with --video-only for a silent preview)")
        sfx = {"cues": [], "score_gain_db": 0.0}
        if sfx_plan_path.is_file():
            sfx = json.loads(sfx_plan_path.read_text(encoding="utf-8-sig"))
        inputs += ["-i", str(score_path)]
        score_idx = audio_input_start
        mix_labels = []
        filters.append(
            f"[{score_idx}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"volume={float(sfx.get('score_gain_db', 0.0))}dB,apad[s0]"
        )
        mix_labels.append("[s0]")
        cues = sfx.get("cues", [])
        cue_i = 0
        for ci, cue in enumerate(cues):
            cut_id = cue.get("cut")
            if cut_id not in run_bounds:
                continue  # cue belongs to a cut not in this cut list
            fpath = cue["file"]
            if fpath.startswith("pack:"):
                src = PACK / fpath.split(":", 1)[1]
            else:
                src = (FILM / fpath).resolve()
            if not src.is_file():
                raise SystemExit(f"SFX file missing for cue {cue.get('id', ci)}: {src}")
            pidx = audio_input_start + 1 + cue_i
            inputs += ["-i", str(src)]
            cue_i += 1
            # source trim in seconds
            dur_s = cue.get("duration_s")
            sin_s = float(cue.get("source_in_s", 0.0))
            trim = f"atrim=start={sin_s:.4f}"
            if dur_s is not None:
                trim += f":end={sin_s + float(dur_s):.4f}"
            trim += ",asetpts=PTS-STARTPTS"
            delay_frames = run_bounds[cut_id][0] + int(cue.get("offset_frames", 0))
            delay_ms = int(round(delay_frames * 1000.0 / FPS))
            fade_out = ""
            if cue.get("fade_out_ms"):
                fo_s = max(0.0, (float(cue["fade_out_ms"]) / 1000.0))
                if dur_s is not None and dur_s > fo_s:
                    fade_out = f",afade=t=out:st={float(dur_s) - fo_s:.3f}:d={fo_s:.3f}"
            lab = f"sfx{cue_i}"
            filters.append(
                f"[{pidx}:a]{trim},aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
                f"volume={float(cue.get('gain_db', 0.0))}dB,adelay={delay_ms}:all=1{fade_out}[{lab}]"
            )
            mix_labels.append(f"[{lab}]")
        n_mix = len(mix_labels)
        if n_mix == 1:
            filters.append(
                f"{mix_labels[0]}atrim=duration={total_s:.4f},asetpts=N/SR/TB,"
                f"loudnorm=I=-14:TP=-2.0:LRA=12,"
                f"alimiter=limit=0.80:attack=5:release=80:level=0:latency=1,aresample=48000[aout]"
            )
        else:
            filters.append(
                "".join(mix_labels) + f"amix=inputs={n_mix}:duration=longest:dropout_transition=0:normalize=0,"
                f"atrim=duration={total_s:.4f},asetpts=N/SR/TB,"
                f"loudnorm=I=-14:TP=-2.0:LRA=12,"
                f"alimiter=limit=0.80:attack=5:release=80:level=0:latency=1,aresample=48000[aout]"
            )
        has_audio = True
        audio_args = ["-map", "[aout]", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]

    # encode settings
    if preview and not args.final_settings:
        vmax = VMAX_PREVIEW
        preset = "fast"
        crf = "18"
    else:
        # fit the whole file inside 48 MB: budget 46.0 MB for video+audio container overhead
        budget_bytes = 46.0 * 1024 * 1024
        total_kbps = budget_bytes * 8.0 / 1000.0 / total_s
        vmax = int(max(2500, min(14000, total_kbps - 224)))
        preset = "medium"
        crf = CRF_FULL

    # Windows caps a command line at 32767 chars; 129 SFX cues overflow inline -filter_complex,
    # so the graph goes into a file read by ffmpeg's -/filter_complex option.
    CACHE.mkdir(parents=True, exist_ok=True)
    graph_path = CACHE / "filter_graph.txt"
    graph_path.write_text(";".join(filters), encoding="utf-8")
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + inputs + [
        "-/filter_complex", str(graph_path),
        "-map", "[vout]",
    ] + (audio_args if has_audio else ["-an"]) + [
        "-c:v", "libx264", "-preset", preset, "-crf", crf,
        "-maxrate", f"{vmax}k", "-bufsize", f"{vmax * 2}k",
        "-pix_fmt", "yuv420p", "-profile:v", "high", "-level", "4.1",
        "-r", "24", "-fps_mode", "cfr", "-frames:v", str(total_frames),
        "-movflags", "+faststart", "-t", f"{total_s:.4f}",
        str(out_path),
    ]

    plan = {
        "out": str(out_path), "cuts": len(cuts), "takes": take_order, "frames": total_frames,
        "seconds": round(total_s, 3), "preview": preview, "audio": has_audio,
        "captions": [f"{cp['cap']['id']}:{cp['sf']}-{cp['ef']}" for cp in cap_meta],
        "vmax_kbps": vmax, "preset": preset, "crf": crf, "filter_blocks": len(filters),
    }
    if args.dry_run:
        print(json.dumps(plan, ensure_ascii=False, indent=2))
        print("graph:", ";".join(filters))
        return 0
    print("assembling:", json.dumps(plan, ensure_ascii=False))
    CACHE.mkdir(parents=True, exist_ok=True)
    run(cmd, capture=True)
    size = out_path.stat().st_size
    dur = probe_duration(out_path)
    w, h, rfps = probe_video(out_path)
    print(f"WROTE {out_path}  {w}x{h} @ {rfps}  {dur:.3f} s  {size / 1024 / 1024:.2f} MB")
    if not preview and size > MAX_FINAL_BYTES:
        print(f"WARNING: final file is {size / 1024 / 1024:.2f} MB, over the 48 MB cap; lower vmax/CRF and rerun")
        return 2
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--takes", help="comma-separated take ids to preview (default: full film)")
    ap.add_argument("--out", help="output mp4 path")
    ap.add_argument("--score", help="score wav path (default film/audio/score.wav)")
    ap.add_argument("--sfx-plan", help="SFX cue plan json (default film/audio/sfx_plan.json)")
    ap.add_argument("--video-only", action="store_true", help="no audio mix")
    ap.add_argument("--with-audio", action="store_true", help="allow audio in a --takes preview")
    ap.add_argument("--no-captions", action="store_true", help="skip caption overlays")
    ap.add_argument("--captions", action="store_true", help="force captions in a preview when their cuts are present")
    ap.add_argument("--final-settings", action="store_true", help="use final bitrate/preset even in a preview")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    return build(args)


if __name__ == "__main__":
    sys.exit(main())
