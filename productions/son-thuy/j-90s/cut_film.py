"""Cuts the full 48 s Son Tinh vs Thuy Tinh film (film-48.mp4):
  - Kept i-v9-look shots (1-flood, 2-thuy-calls, 6-house), untouched frames
  - Code-rendered Linh cameo cutaway from cameo/linh.png (slow push-in + painted rain streaks)
  - Pilot shots (p1-p4) at exact pilot-fast-b anime timing, hard-cut joins (no internal fades)
  - 5 new/retake Omni takes (r1, r2, n3, n4-buildup, n5-last-clash-v2) at speed-B anime timing
  - Hard cut to black on final impact
  - One continuous instrumental score (no restarts), lull at Linh, build through armour to climax,
    hit-synced percussion/SFX on every contact frame, -14 LUFS, true peak <= -1.0 dBFS.

  python -X utf8 productions/son-thuy/j-90s/cut_film.py
"""
import random
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw

H = Path(__file__).resolve().parent
ROOT = H.parents[2]
FPS = 24
W, HT = 1920, 1080
SCORE = ROOT / "productions/son-thuy/c-manhua/film/music/candA-Mountain-Flood.wav"
SFX_DIR = ROOT / "productions/tuong-gioi-storyboard/v11/audio/sfx"

V9_TAKES = ROOT / "productions/son-thuy/i-v9-look/takes"
PILOT_DIR = H / "pilot"
FILM_DIR = H / "film"

PLAN = [
    ("1-flood", V9_TAKES / "1-flood.mp4", 1.15, [(19, 134, 1.00, "play")]),
    ("2-thuy-calls", V9_TAKES / "2-thuy-calls.mp4", 1.10, [(10, 130, 1.05, "play")]),
    ("r1-torrent", FILM_DIR / "r1-torrent-retake.mp4", 1.15, [
        (0, 44, 1.85, "windup"), (44, 51, 1.00, "contact"), (51, 150, 1.50, "after"),
    ]),
    ("r2-stamp", FILM_DIR / "r2-stamp-retake.mp4", 1.20, [
        (0, 24, 1.85, "windup"), (24, 31, 1.00, "contact"), (31, 156, 1.50, "after"),
    ]),
    ("6-house", V9_TAKES / "6-house_3.mp4", 1.10, [(7, 137, 1.00, "play")]),
    ("linh-cameo", "LINH", 0.0, [(0, 36, 1.00, "cameo")]),
    ("n3-leadin", FILM_DIR / "n3-fight-leadin.mp4", 1.15, [
        (0, 44, 1.85, "windup"), (44, 51, 1.00, "contact"),
        (51, 96, 1.50, "after"), (96, 103, 1.00, "contact2"), (103, 138, 1.50, "after"),
    ]),
    ("p1-magma", PILOT_DIR / "p1-magma-strike.mp4", 1.15, [
        (16, 53, 2.00, "windup"), (53, 59, 1.00, "contact"), (59, 139, 1.50, "after"),
    ]),
    ("p2-whip", PILOT_DIR / "p2-water-whip.mp4", 1.15, [
        (24, 46, 1.85, "windup"), (46, 52, 1.00, "contact"), (52, 108, 1.50, "after"),
    ]),
    ("p3-pushback", PILOT_DIR / "p3-brace-pushback.mp4", 1.20, [
        (28, 50, 1.85, "windup"), (50, 57, 1.00, "contact"), (57, 116, 1.50, "after"),
    ]),
    ("p4-clash", PILOT_DIR / "p4-clash-retake.mp4", 1.25, [
        (65, 71, 1.85, "windup"), (71, 78, 1.00, "contact"), (78, 140, 1.50, "after"),
    ]),
    ("n4-buildup", FILM_DIR / "n4-buildup.mp4", 1.20, [
        (0, 40, 1.85, "windup"), (40, 48, 1.00, "contact"), (48, 174, 1.50, "after"),
    ]),
    ("n5-clash-v2", FILM_DIR / "n5-last-clash-v2.mp4", 1.25, [
        (0, 48, 1.85, "windup"), (48, 56, 1.00, "contact"), (56, 168, 1.50, "after"),
    ]),
]

CONTACT_SFX = {
    ("r1-torrent", "contact"):  [("boom.wav", 0.00, 0.90), ("hit.wav", 0.03, 0.65)],
    ("r2-stamp", "contact"):    [("stomp.wav", 0.00, 0.95), ("boom.wav", 0.04, 0.80)],
    ("n3-leadin", "contact"):   [("hit.wav", 0.00, 0.75), ("whoosh.wav", 0.02, 0.70)],
    ("n3-leadin", "contact2"):  [("stomp.wav", 0.00, 0.85)],
    ("p1-magma", "contact"):    [("stomp.wav", 0.00, 0.95), ("boom.wav", 0.03, 0.72)],
    ("p2-whip", "contact"):     [("whoosh.wav", -0.04, 0.90), ("hit.wav", 0.02, 0.58)],
    ("p3-pushback", "contact"): [("boom.wav", 0.00, 0.95), ("hit.wav", 0.03, 0.75)],
    ("p4-clash", "contact"):    [("boom.wav", 0.00, 1.00), ("gong.wav", 0.02, 0.45), ("thunder.wav", 0.10, 0.65)],
    ("n4-buildup", "contact"):  [("hit.wav", 0.00, 0.80), ("thunder.wav", 0.04, 0.70)],
    ("n5-clash-v2", "contact"): [("boom.wav", 0.00, 1.00), ("gong.wav", 0.02, 0.55), ("thunder.wav", 0.08, 0.80)],
}


def pick_frames(start_f, end_f, speed):
    out, k = [], 0
    while True:
        f = start_f + round(k * speed)
        if f >= end_f:
            break
        if not out or f > out[-1]:
            out.append(f)
        k += 1
    return out


def select_expr(frames):
    """Compact select expression collapsing contiguous runs into between(n,a,b)."""
    runs, a, b = [], frames[0], frames[0]
    for f in frames[1:]:
        if f == b + 1:
            b = f
        else:
            runs.append((a, b))
            a = b = f
    runs.append((a, b))
    parts = [f"eq(n\\,{x})" if x == y else f"between(n\\,{x}\\,{y})" for x, y in runs]
    # Split into balanced binary tree so ffmpeg parser never hits recursion limit
    while len(parts) > 1:
        nxt = []
        for i in range(0, len(parts), 2):
            nxt.append(f"({parts[i]}+{parts[i+1]})" if i + 1 < len(parts) else parts[i])
        parts = nxt
    return parts[0]


def render_linh_cameo(out_mp4, n_frames=36):
    src = Image.open(H / "cameo" / "linh.png").convert("RGBA")
    sw, sh = src.size
    rng = random.Random(2712)
    drops = [
        (rng.uniform(0, W), rng.uniform(0, HT), rng.uniform(35, 85), rng.uniform(55, 110), rng.randint(28, 70))
        for _ in range(160)
    ]
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        for idx in range(n_frames):
            t = idx / max(1, n_frames - 1)
            zoom = 1.0 + 0.065 * t
            cw, ch = sw / zoom, sh / zoom
            cx = sw * (0.50 + 0.05 * t)
            cy = sh * (0.50 + 0.04 * t)
            x0 = max(0.0, min(sw - cw, cx - cw / 2))
            y0 = max(0.0, min(sh - ch, cy - ch / 2))
            frame = src.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, HT), Image.Resampling.LANCZOS)
            overlay = Image.new("RGBA", (W, HT), (0, 0, 0, 0))
            draw = ImageDraw.Draw(overlay)
            for bx, by, length, spd, alpha in drops:
                y = (by + idx * spd) % (HT + 120) - 60
                x = (bx + idx * spd * 0.24) % (W + 120) - 60
                draw.line([(x, y), (x + length * 0.24, y + length)], fill=(195, 210, 220, alpha), width=1)
            Image.alpha_composite(frame, overlay).convert("RGB").save(td / f"f{idx:03d}.png")
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error",
            "-framerate", str(FPS), "-i", str(td / "f%03d.png"),
            "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", str(out_mp4),
        ], check=True)


def main():
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        seg_files = []
        audio_cmd, audio_graph, a_labels = ["ffmpeg", "-y", "-loglevel", "error"], [], []
        a_in_idx = 0
        contacts = []
        linh_window = None
        buildup_start = None
        out_frame = 0

        for i, (sid, src_path, gain, segs) in enumerate(PLAN):
            shot_start_f = out_frame
            seg_mp4 = td / f"seg_{i:02d}_{sid}.mp4"

            if src_path == "LINH":
                n_f = segs[0][1] - segs[0][0]
                render_linh_cameo(seg_mp4, n_frames=n_f)
                out_frame += n_f
                linh_window = (shot_start_f / FPS, out_frame / FPS)
            else:
                if sid == "n4-buildup":
                    buildup_start = shot_start_f / FPS
                take_frames = []
                seg_a_lbls = []
                audio_cmd += ["-i", str(src_path)]
                cur_in = a_in_idx
                a_in_idx += 1

                for j, (s_f, e_f, spd, role) in enumerate(segs):
                    frames = pick_frames(s_f, e_f, spd)
                    if (sid, role) in CONTACT_SFX:
                        contacts.append((sid, role, s_f, out_frame, out_frame / FPS))
                    take_frames.extend(frames)
                    out_frame += len(frames)
                    t0, t1 = s_f / FPS, e_f / FPS
                    lbl = f"as{i}_{j}"
                    audio_graph.append(
                        f"[{cur_in}:a]atrim={t0:.4f}:{t1:.4f},asetpts=PTS-STARTPTS,"
                        f"atempo={spd:.4f},aresample=48000,aformat=channel_layouts=stereo[{lbl}]"
                    )
                    seg_a_lbls.append(f"[{lbl}]")

                # Render video segment independently (whole source frames, zero blending)
                vf = f"select='{select_expr(take_frames)}',setpts=N/({FPS}*TB),scale={W}:{HT}:flags=lanczos,setsar=1,format=yuv420p"
                subprocess.run([
                    "ffmpeg", "-y", "-loglevel", "error", "-i", str(src_path),
                    "-vf", vf, "-an", "-r", str(FPS),
                    "-c:v", "libx264", "-crf", "15", "-preset", "fast", str(seg_mp4),
                ], check=True)

                ms = round((shot_start_f / FPS) * 1000)
                audio_graph.append(
                    "".join(seg_a_lbls)
                    + f"concat=n={len(seg_a_lbls)}:v=0:a=1,"
                    + f"volume={gain},afade=t=in:d=0.02,adelay={ms}:all=1[a{i}]"
                )
                a_labels.append(f"[a{i}]")

            seg_files.append(seg_mp4)
            print(f"  shot {sid:12s}: {shot_start_f/FPS:5.2f}-{out_frame/FPS:5.2f} s ({out_frame - shot_start_f:3d} f)")

        # Final hard cut to black on impact (5 frames = 0.21 s, < 0.3 s)
        black_f = 5
        black_mp4 = td / "seg_99_black.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "lavfi", "-i", f"color=c=black:s={W}x{HT}:r={FPS}:d={black_f/FPS:.4f}",
            "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", str(black_mp4),
        ], check=True)
        seg_files.append(black_mp4)

        content_s = out_frame / FPS
        total_f = out_frame + black_f
        total_s = total_f / FPS

        # Concat video segments (hard cuts, exact whole frames)
        v_list = td / "vlist.txt"
        v_list.write_text("\n".join(f"file '{p.as_posix()}'" for p in seg_files), encoding="utf-8")
        v_cat = td / "video_all.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
            "-i", str(v_list), "-c", "copy", str(v_cat),
        ], check=True)

        # Continuous instrumental score (no restarts), lull at Linh, crescendo through armour
        score_in = a_in_idx
        a_in_idx += 1
        audio_cmd += ["-i", str(SCORE)]
        l0, l1 = linh_window
        b0 = buildup_start
        vol_expr = (
            f"if(between(t,{l0:.2f},{l1:.2f}),0.16,"
            f"if(gte(t,{b0:.2f}),0.36+0.14*(t-{b0:.2f})/{max(1.0, content_s - b0):.2f},0.34))"
        )
        audio_graph.append(
            f"[{score_in}:a]atrim=4.0:{4.0 + content_s:.3f},asetpts=PTS-STARTPTS,"
            f"aresample=48000,aformat=channel_layouts=stereo,"
            f"volume='{vol_expr}':eval=frame,"
            f"afade=t=in:d=0.35,afade=t=out:st={content_s - 0.12:.3f}:d=0.12[score]"
        )
        a_labels.append("[score]")

        # Rain bed during Linh cameo lull
        audio_graph.append(
            f"anoisesrc=c=pink:r=48000:d={l1 - l0 + 0.3:.3f}:a=0.35,bandpass=f=2400:w=1800,"
            f"afade=t=in:d=0.15,afade=t=out:st={l1 - l0:.3f}:d=0.3,volume=0.22,"
            f"aformat=channel_layouts=stereo,adelay={round(l0 * 1000)}:all=1[linhrain]"
        )
        a_labels.append("[linhrain]")

        # Hit-synced percussion & SFX on every contact frame
        for sid, role, src_f, of, ot in contacts:
            for sfx_name, offset, g in CONTACT_SFX[(sid, role)]:
                t_hit = max(0.0, ot + offset)
                audio_cmd += ["-i", str(SFX_DIR / sfx_name)]
                lbl = f"h{a_in_idx}"
                audio_graph.append(
                    f"[{a_in_idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
                    f"volume={g},adelay={round(t_hit * 1000)}:all=1[{lbl}]"
                )
                a_labels.append(f"[{lbl}]")
                print(f"  hit  {sid:12s} ({role}): out_f={of} ({ot:.3f}s) -> {sfx_name} @ {t_hit:.3f}s")
                a_in_idx += 1

        # Storm sub-rumble cut on final black
        audio_graph.append(
            f"anoisesrc=c=brown:r=48000:d={content_s:.3f}:a=0.40,lowpass=f=85,"
            f"tremolo=f=0.22:d=0.4,volume=0.22,aformat=channel_layouts=stereo[rumble]"
        )
        a_labels.append("[rumble]")

        audio_graph.append(
            "".join(a_labels)
            + f"amix=inputs={len(a_labels)}:normalize=0:duration=longest,"
            + f"atrim=0:{total_s:.4f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,"
            + f"volume=1.10,alimiter=limit=0.84:level=0,"
            + f"afade=t=out:st={content_s:.3f}:d=0.15[a]"
        )

        a_wav = td / "audio_all.wav"
        subprocess.run(
            audio_cmd + ["-filter_complex", ";".join(audio_graph), "-map", "[a]", "-t", f"{total_s:.4f}", str(a_wav)],
            check=True,
        )

        # Final mux
        out = H / "film-48.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", str(v_cat), "-i", str(a_wav),
            "-map", "0:v", "-map", "1:a",
            "-c:v", "libx264", "-crf", "17", "-preset", "medium",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            "-t", f"{total_s:.4f}", str(out),
        ], check=True)
        print(f"WROTE {out} ({total_s:.3f} s, {total_f} frames @ {FPS} fps)")


if __name__ == "__main__":
    main()
