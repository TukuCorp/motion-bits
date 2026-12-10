"""Assemble the 60.0 s Tưởng Giới v8 silent cut (or audio-muxed final cut).

Reads productions/tuong-gioi-storyboard/v8/prod/shots-v8.json for exact shot
order, durations (sum 60.0 s = 1440 frames @ 24 fps), transitions, reused v7
takes (s02/s03/s05), and Vietnamese ASS subtitles. Supports:
  - Silent cut with 48 kHz stereo silent audio slot (default)
  - Full mix assembly (--audio <wav>)
  - Instant stream-copy audio remux (--remux-video <mp4> --audio <wav>)
  - Pipeline dry-run (--dry-run) using placeholder clips for unshot takes
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path("C:/Users/tukum/Downloads/motion-bits")
PROD_DIR = REPO_ROOT / "productions/tuong-gioi-storyboard/v8/prod"
SHOTS_JSON = PROD_DIR / "shots-v8.json"
FRAMES_DIR = PROD_DIR / "frames"
TAKES_DIR = PROD_DIR / "takes"
MANIFEST_JSON = TAKES_DIR / "manifest.json"
TITLE_SVG = REPO_ROOT / "productions/tuong-gioi-storyboard/v8/sketches/_title_paths.svg"
RENDER_S10 = PROD_DIR / "tools/render_s10.py"
NOTO_SANS_BOLD = Path("C:/Windows/Fonts/NotoSans-Bold.ttf")

FPS = 24
TOTAL_DUR_S = 60.0

ASS_HEADER = """[Script Info]
Title: Tuong Gioi v8 Subtitles
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Scrim,Noto Sans,62,&H46080A0C,&H00000000,&HFF000000,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: SubVI,Noto Sans,62,&H00FFFFFF,&H000000FF,&H00080A0C,&H78000000,-1,0,0,0,100,100,0.6,0,1,3.5,2.2,2,120,120,38,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def fmt_ass_time(sec: float) -> str:
    cs = int(round(max(0.0, sec) * 100.0))
    h, rem = divmod(cs, 360000)
    m, rem = divmod(rem, 6000)
    s, c = divmod(rem, 100)
    return f"{h}:{m:02d}:{s:02d}.{c:02d}"


def write_ass(shots: list[dict], ass_path: Path) -> Path:
    """Write UTF-8-BOM ASS subtitle file matching v7 62px Noto Sans Bold + scrim spec."""
    lines = [ASS_HEADER.rstrip("\n")]
    scrim_shape = "{\\pos(0,0)\\blur18\\fad(160,160)\\p1}m 0 895 l 1920 895 l 1920 1080 l 0 1080{\\p0}"
    n = len(shots)
    for idx, sh in enumerate(shots):
        sub_vi = str(sh.get("subtitle_vi", "")).strip()
        if not sub_vi:
            continue
        t0 = float(sh["t0"])
        t1 = float(sh["t1"])
        fade_in = str(sh.get("transition_in", "")).startswith("fade_black")
        next_fade = (idx + 1 < n) and str(shots[idx + 1].get("transition_in", "")).startswith("fade_black")
        pad_in = 0.35 if fade_in else 0.18
        pad_out = 0.35 if next_fade else 0.18
        if (t1 - t0) <= 3.2:
            pad_in = min(pad_in, 0.18)
            pad_out = min(pad_out, 0.28 if next_fade else 0.15)
        start = fmt_ass_time(t0 + pad_in)
        end = fmt_ass_time(max(t0 + pad_in + 0.5, t1 - pad_out))
        ass_text = sub_vi.replace("\r\n", "\n").replace("\n", "\\N")
        lines.append(f"Dialogue: 0,{start},{end},Scrim,,0,0,0,,{scrim_shape}")
        lines.append(f"Dialogue: 1,{start},{end},SubVI,,0,0,0,,{{\\fad(160,160)}}{ass_text}")
    ass_path.parent.mkdir(parents=True, exist_ok=True)
    ass_path.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")
    return ass_path


def run_cmd(cmd: list[str], cwd: Path | None = None) -> None:
    print("CMD:", " ".join(cmd))
    res = subprocess.run(cmd, cwd=str(cwd) if cwd else None)
    if res.returncode != 0:
        raise RuntimeError(f"command failed with exit code {res.returncode}")


def load_manifest(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, dict) and "shots" in raw and isinstance(raw["shots"], dict):
        return raw["shots"]
    if isinstance(raw, dict):
        return raw
    return {}


def make_placeholder_clip(shot: dict, dst_mp4: Path) -> Path:
    """Create a labeled moving placeholder clip for --dry-run testing only."""
    dur = float(shot["dur"])
    sid = shot["id"]
    title = f"{sid} ({shot['beat']}) — {shot.get('title_en', '')} [{dur:.1f}s]"
    png_path = dst_mp4.with_suffix(".png")
    im = Image.new("RGB", (1280, 720), (236, 232, 224))
    draw = ImageDraw.Draw(im)
    draw.rectangle([28, 28, 1252, 692], outline=(47, 191, 165), width=6)
    font_lg = ImageFont.truetype(str(NOTO_SANS_BOLD), 42) if NOTO_SANS_BOLD.exists() else ImageFont.load_default()
    font_sm = ImageFont.truetype(str(NOTO_SANS_BOLD), 26) if NOTO_SANS_BOLD.exists() else ImageFont.load_default()
    draw.text((640, 290), title, fill=(26, 26, 26), font=font_lg, anchor="mm")
    draw.text((640, 360), "DRY-RUN PLACEHOLDER — AWAITING L2 TAKE", fill=(90, 90, 90), font=font_sm, anchor="mm")
    im.save(png_path)
    # Add gentle scrolling teal bar so active_roi_motion passes on dry-run too
    vf = f"drawbox=x='mod(t*220,1180)':y=440:w=100:h=24:color=0x2fbfa5:t=fill"
    run_cmd([
        "ffmpeg", "-y", "-loop", "1", "-t", f"{dur:.3f}", "-r", str(FPS),
        "-i", str(png_path), "-vf", vf,
        "-c:v", "libx264", "-crf", "22", "-pix_fmt", "yuv420p", str(dst_mp4),
    ])
    return dst_mp4


def resolve_shot_sources(shots: list[dict], manifest: dict[str, dict], dry_run: bool, skip_s10_render: bool) -> list[dict]:
    """Resolve input clip path and exact trim [in, out] for every shot."""
    resolved = []
    dry_dir = PROD_DIR / "_dryrun"
    if dry_run:
        dry_dir.mkdir(parents=True, exist_ok=True)

    for sh in shots:
        sid = sh["id"]
        dur = float(sh["dur"])
        trim_in, trim_out = map(float, sh["trim_span_s"])
        reuse = sh.get("reuse_v7") or {}

        if sh.get("method") == "still+push":
            s10_mp4 = dry_dir / "s10_poster_dry.mp4" if dry_run else TAKES_DIR / "s10_poster.mp4"
            still = FRAMES_DIR / "s10_start.png"
            preview = (dry_dir if dry_run else PROD_DIR) / "s10_title_preview.png"
            if dry_run:
                cmd = [
                    sys.executable, "-X", "utf8", str(RENDER_S10),
                    "--svg", str(TITLE_SVG), "--out", str(s10_mp4), "--preview", str(preview),
                ]
                cmd += ["--still", str(still)] if still.exists() else ["--test-paper"]
                run_cmd(cmd)
            else:
                if not skip_s10_render or not s10_mp4.exists():
                    if not still.exists():
                        raise FileNotFoundError(f"Missing s10 poster still: {still}")
                    run_cmd([
                        sys.executable, "-X", "utf8", str(RENDER_S10),
                        "--still", str(still), "--svg", str(TITLE_SVG),
                        "--out", str(s10_mp4), "--preview", str(preview),
                    ])
            resolved.append({"shot": sh, "path": s10_mp4, "trim_in": 0.0, "trim_out": dur, "is_s10": True})
            continue

        if reuse.get("reusable") and reuse.get("source_clip"):
            src = REPO_ROOT / reuse["source_clip"]
            if not src.exists():
                raise FileNotFoundError(f"Missing reused v7 clip for {sid}: {src}")
            resolved.append({"shot": sh, "path": src, "trim_in": trim_in, "trim_out": trim_out, "is_s10": False})
            continue

        # New F2V shot: check manifest first, then prod/takes/<sid>_t*.mp4
        entry = manifest.get(sid)
        clip_path: Path | None = None
        if isinstance(entry, dict) and entry.get("file"):
            p = Path(entry["file"])
            clip_path = p if p.is_absolute() else REPO_ROOT / p
            if "trim_in" in entry and "trim_out" in entry:
                trim_in = float(entry["trim_in"])
                trim_out = float(entry["trim_out"])
        else:
            candidates = sorted(TAKES_DIR.glob(f"{sid}_t*.mp4")) if TAKES_DIR.exists() else []
            if candidates:
                clip_path = candidates[-1]

        if clip_path is None or not clip_path.exists():
            if dry_run:
                clip_path = make_placeholder_clip(sh, dry_dir / f"{sid}_dry.mp4")
                trim_in, trim_out = 0.0, dur
            else:
                raise FileNotFoundError(f"Missing take for {sid} in {TAKES_DIR} (checked manifest and {sid}_t*.mp4)")

        # Guard trim length equals target dur (+/- 0.05 s tolerance)
        if abs((trim_out - trim_in) - dur) > 0.05:
            raise ValueError(f"{sid}: trim span [{trim_in}, {trim_out}] != shot dur {dur}")
        resolved.append({"shot": sh, "path": clip_path, "trim_in": trim_in, "trim_out": trim_out, "is_s10": False})

    return resolved


def assemble_video(resolved: list[dict], ass_path: Path, out_mp4: Path, audio_path: Path | None) -> None:
    cmd = ["ffmpeg", "-y"]
    for item in resolved:
        cmd += ["-i", str(item["path"])]

    n = len(resolved)
    if audio_path:
        cmd += ["-i", str(audio_path)]
        audio_map = ["-map", f"{n}:a:0", "-af", f"apad,atrim=0:{TOTAL_DUR_S:.3f},asetpts=PTS-STARTPTS"]
    else:
        # Leave clean 48 kHz stereo silent audio slot for later instant remux
        cmd += ["-f", "lavfi", "-t", f"{TOTAL_DUR_S:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
        audio_map = ["-map", f"{n}:a:0"]

    filter_parts = []
    concat_labels = []
    for idx, item in enumerate(resolved):
        sh = item["shot"]
        dur = float(sh["dur"])
        n_fr = int(round(dur * FPS))
        t_in = item["trim_in"]
        fade_in = str(sh.get("transition_in", "")).startswith("fade_black")
        next_fade = (idx + 1 < n) and str(resolved[idx + 1]["shot"].get("transition_in", "")).startswith("fade_black")

        chain = [
            f"[{idx}:v]fps={FPS}",
            "tpad=stop_mode=clone:stop=8",
            f"trim=start={t_in:.3f}",
            "setpts=PTS-STARTPTS",
            f"trim=start_frame=0:end_frame={n_fr}",
            "setpts=PTS-STARTPTS",
            "scale=1920:1080:flags=lanczos",
            "setsar=1",
        ]
        # s10 already bakes its own fade-in (0.30s) and end resolve fade-out (0.40s)
        if not item["is_s10"]:
            if fade_in:
                chain.append("fade=t=in:st=0:d=0.30")
            if next_fade:
                chain.append(f"fade=t=out:st={max(0.0, dur - 0.30):.2f}:d=0.30")
        lbl = f"[v{idx}]"
        filter_parts.append(",".join(chain) + lbl)
        concat_labels.append(lbl)

    filter_parts.append(
        f"{''.join(concat_labels)}concat=n={n}:v=1:a=0,"
        f"ass=filename='{ass_path.name}':fontsdir='C\\:/Windows/Fonts'[vout]"
    )
    fc = ";".join(filter_parts)

    cmd += [
        "-filter_complex", fc,
        "-map", "[vout]",
        *audio_map,
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-t", f"{TOTAL_DUR_S:.3f}",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    run_cmd(cmd, cwd=ass_path.parent)


def remux_audio(video_in: Path, audio_in: Path, out_mp4: Path) -> None:
    cmd = [
        "ffmpeg", "-y",
        "-i", str(video_in),
        "-i", str(audio_in),
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-af", f"apad,atrim=0:{TOTAL_DUR_S:.3f},asetpts=PTS-STARTPTS",
        "-t", f"{TOTAL_DUR_S:.3f}",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    run_cmd(cmd, cwd=out_mp4.parent)


def main() -> int:
    ap = argparse.ArgumentParser(description="Assemble Tưởng Giới v8 60.0 s cut")
    ap.add_argument("--shots", default=str(SHOTS_JSON), help="Path to shots-v8.json")
    ap.add_argument("--manifest", default=str(MANIFEST_JSON), help="Optional takes/manifest.json")
    ap.add_argument("--audio", default=None, help="Optional mastered 60s audio WAV/MP3 (default: silent slot)")
    ap.add_argument("--remux-video", default=None, help="Stream-copy video from existing silent MP4 with --audio")
    ap.add_argument("--out", default=str(PROD_DIR / "tuong-gioi-v8-silent.mp4"), help="Output MP4 path")
    ap.add_argument("--ass", default=str(PROD_DIR / "v8_subs.ass"), help="Output ASS subtitle path")
    ap.add_argument("--dry-run", action="store_true", help="Use placeholders for unshot takes to test full pipeline")
    ap.add_argument("--skip-s10-render", action="store_true", help="Reuse existing prod/takes/s10_poster.mp4")
    args = ap.parse_args()

    out_mp4 = Path(args.out)
    audio_path = Path(args.audio) if args.audio else None

    if args.remux_video:
        if not audio_path:
            raise ValueError("--remux-video requires --audio")
        remux_audio(Path(args.remux_video), audio_path, out_mp4)
        return 0

    data = json.loads(Path(args.shots).read_text(encoding="utf-8"))
    shots = data.get("shots", [])
    total = round(sum(float(s["dur"]) for s in shots), 3)
    if abs(total - TOTAL_DUR_S) > 0.01:
        raise ValueError(f"Shot durations sum to {total} s != {TOTAL_DUR_S} s")

    ass_path = write_ass(shots, Path(args.ass))
    manifest = load_manifest(Path(args.manifest))
    resolved = resolve_shot_sources(shots, manifest, args.dry_run, args.skip_s10_render)

    print("Shot map:")
    for r in resolved:
        s = r["shot"]
        print(f"  {s['id']} ({s['t0']:.1f}-{s['t1']:.1f}s) <- {r['path'].name} [{r['trim_in']:.2f}..{r['trim_out']:.2f}s]")

    assemble_video(resolved, ass_path, out_mp4, audio_path)
    print(f"OK assembled {out_mp4}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
