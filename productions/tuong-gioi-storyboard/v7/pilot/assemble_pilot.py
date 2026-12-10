"""Assemble the 22.0s Tưởng Giới v7 3-beat pilot (hard cuts, 0.3s fades, ASS subs).

Drops Veo native AAC audio streams from all source takes. Supports:
  - Silent-bed draft (default when --audio is omitted)
  - Final mix assembly (--audio <wav>)
  - Instant stream-copy remux (--remux-video <mp4> --audio <wav> --out <mp4>)
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v7")
PILOT_DIR = ROOT / "pilot"
FLOW_DIR = ROOT / "lanes" / "v7flow"
BEATS_PATH = ROOT / "beats-v7.json"

SUB_WINDOWS = {
    "v7_03": ("0:00:00.60", "0:00:07.30"),
    "v7_05": ("0:00:08.55", "0:00:15.45"),
    "v7_06": ("0:00:16.35", "0:00:21.40"),
}

ASS_HEADER = """[Script Info]
Title: Tuong Gioi v7 Pilot Subtitles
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


def write_ass(beats_path: Path, ass_path: Path) -> Path:
    data = json.loads(beats_path.read_text(encoding="utf-8"))
    lines = [ASS_HEADER.rstrip("\n")]
    # Soft bottom scrim bar spanning y=885..1080 (bottom ~18% with feathered top edge)
    scrim_shape = "{\\pos(0,0)\\blur18\\fad(180,180)\\p1}m 0 895 l 1920 895 l 1920 1080 l 0 1080{\\p0}"
    for beat in data.get("beats", []):
        bid = beat.get("id")
        if not beat.get("pilot") or bid not in SUB_WINDOWS:
            continue
        start, end = SUB_WINDOWS[bid]
        sub_vi = str(beat.get("sub_vi", "")).strip()
        if not sub_vi:
            continue
        ass_text = sub_vi.replace("\r\n", "\n").replace("\n", "\\N")
        lines.append(f"Dialogue: 0,{start},{end},Scrim,,0,0,0,,{scrim_shape}")
        lines.append(f"Dialogue: 1,{start},{end},SubVI,,0,0,0,,{{\\fad(180,180)}}{ass_text}")
    ass_path.parent.mkdir(parents=True, exist_ok=True)
    # UTF-8 with BOM ensures libass on Windows renders Vietnamese diacritics cleanly.
    ass_path.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")
    return ass_path


def run_cmd(cmd: list[str], cwd: Path) -> None:
    print("CMD:", " ".join(cmd))
    res = subprocess.run(cmd, cwd=str(cwd))
    if res.returncode != 0:
        raise RuntimeError(f"command failed with exit code {res.returncode}")


def assemble_video(out_mp4: Path, ass_path: Path, audio_path: Path | None) -> None:
    c03 = FLOW_DIR / "v7_03_t1.mp4"
    c05 = FLOW_DIR / "v7_05_t1.mp4"
    c06 = FLOW_DIR / "v7_06_t1.mp4"
    for p in (c03, c05, c06):
        if not p.exists():
            raise FileNotFoundError(f"missing pilot take: {p}")

    # Exact frame timing at 24 fps:
    # v7_03: 190 native frames + 2 cloned frames (under fade-to-black) = 192 fr = 8.000 s
    # v7_05: 190 native frames + 2 cloned frames (end hold) = 192 fr = 8.000 s
    # v7_06: span 0.00-6.00 s = 144 fr = 6.000 s (per v7flow NOTES.md)
    # Total: 528 frames = 22.000 s exact. All Veo AAC audio dropped.
    fc = (
        "[0:v]fps=24,tpad=stop_mode=clone:stop=2,trim=start_frame=0:end_frame=192,"
        "setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,setsar=1,"
        "fade=t=in:st=0:d=0.30,fade=t=out:st=7.70:d=0.30[v0];"
        "[1:v]fps=24,tpad=stop_mode=clone:stop=2,trim=start_frame=0:end_frame=192,"
        "setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,setsar=1,"
        "fade=t=in:st=0:d=0.30[v1];"
        "[2:v]fps=24,trim=start=0:end=6.0,trim=start_frame=0:end_frame=144,"
        "setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,setsar=1,"
        "fade=t=out:st=5.70:d=0.30[v2];"
        f"[v0][v1][v2]concat=n=3:v=1:a=0,ass=filename='{ass_path.name}':fontsdir='C\\:/Windows/Fonts'[vout]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-i", str(c03),
        "-i", str(c05),
        "-i", str(c06),
    ]
    if audio_path:
        cmd += ["-i", str(audio_path)]
        audio_map = ["-map", "3:a:0", "-af", "apad,atrim=0:22.0,asetpts=PTS-STARTPTS"]
    else:
        cmd += ["-f", "lavfi", "-t", "22.0", "-i", "anullsrc=r=48000:cl=stereo"]
        audio_map = ["-map", "3:a:0"]

    cmd += [
        "-filter_complex", fc,
        "-map", "[vout]",
        *audio_map,
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-t", "22.0",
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
        "-af", "apad,atrim=0:22.0,asetpts=PTS-STARTPTS",
        "-t", "22.0",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    run_cmd(cmd, cwd=out_mp4.parent)


def main() -> int:
    ap = argparse.ArgumentParser(description="Assemble Tưởng Giới v7 22s pilot")
    ap.add_argument("--audio", default=None, help="Optional mastered 22s audio WAV/MP3 (default: silent bed)")
    ap.add_argument("--remux-video", default=None, help="Existing assembled MP4 to stream-copy video from")
    ap.add_argument("--out", default=str(PILOT_DIR / "tuong-gioi-v7-pilot.mp4"), help="Output MP4 path")
    ap.add_argument("--ass", default=str(PILOT_DIR / "pilot_subs.ass"), help="Output ASS subtitle path")
    args = ap.parse_args()

    out_mp4 = Path(args.out)
    audio_path = Path(args.audio) if args.audio else None

    if args.remux_video:
        if not audio_path:
            raise ValueError("--remux-video requires --audio")
        remux_audio(Path(args.remux_video), audio_path, out_mp4)
    else:
        ass_path = write_ass(BEATS_PATH, Path(args.ass))
        assemble_video(out_mp4, ass_path, audio_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
