"""Builds F1 speed variants without touching pilot.mp4:
  - pilot-fast-a.mp4: steady 1.5x, whole source frames, no blending/interpolation
  - pilot-fast-b.mp4: anime timing (1.85-2.0x windup/travel, 0.25-0.29 s at 1.0x on contact, 1.5x aftermath)

Both rebuild sound: music at 1.0x normal speed/pitch, take audio re-timed with atempo (no pitch jump),
every drum/SFX moved to the exact new contact frame, normalized to -14 LUFS with true peak <= -1.0 dBFS.

  python -X utf8 productions/son-thuy/j-90s/cut_fast.py
"""
import subprocess
from pathlib import Path

H = Path(__file__).resolve().parent
ROOT = H.parents[2]
FPS = 24
SCORE = ROOT / "productions/son-thuy/c-manhua/film/music/candA-Mountain-Flood.wav"
SFX_DIR = ROOT / "productions/tuong-gioi-storyboard/v11/audio/sfx"

# Whole-frame segments: (take_name, audio_gain, [(start_f, end_f, speed, role), ...])
# Contact frames are the start of each "contact" sub-segment.
SPECS = {
    "pilot-fast-a": [
        ("p1-magma-strike", 1.15, [(16, 53, 1.5, "windup"), (53, 59, 1.5, "contact"), (59, 139, 1.5, "after")]),
        ("p2-water-whip",   1.15, [(24, 46, 1.5, "windup"), (46, 52, 1.5, "contact"), (52, 108, 1.5, "after")]),
        ("p3-brace-pushback", 1.20, [(28, 50, 1.5, "windup"), (50, 57, 1.5, "contact"), (57, 116, 1.5, "after")]),
        ("p4-clash-retake", 1.25, [(65, 71, 1.5, "windup"), (71, 78, 1.5, "contact"), (78, 140, 1.5, "after")]),
    ],
    "pilot-fast-b": [
        ("p1-magma-strike", 1.15, [(16, 53, 2.0, "windup"),  (53, 59, 1.0, "contact"), (59, 139, 1.5, "after")]),
        ("p2-water-whip",   1.15, [(24, 46, 1.85, "windup"), (46, 52, 1.0, "contact"), (52, 108, 1.5, "after")]),
        ("p3-brace-pushback", 1.20, [(28, 50, 1.85, "windup"), (50, 57, 1.0, "contact"), (57, 116, 1.5, "after")]),
        ("p4-clash-retake", 1.25, [(65, 71, 1.85, "windup"), (71, 78, 1.0, "contact"), (78, 140, 1.5, "after")]),
    ],
}

# SFX fired at each take's contact frame: list of (sfx_file, offset_s, gain)
CONTACT_SFX = {
    "p1-magma-strike":   [("stomp.wav", 0.00, 0.95), ("boom.wav", 0.03, 0.72)],
    "p2-water-whip":     [("whoosh.wav", -0.04, 0.92), ("hit.wav", 0.02, 0.58)],
    "p3-brace-pushback": [("boom.wav", 0.00, 0.95), ("hit.wav", 0.03, 0.75)],
    "p4-clash-retake":   [("boom.wav", 0.00, 1.00), ("gong.wav", 0.02, 0.45), ("thunder.wav", 0.10, 0.65)],
}


def pick_frames(start_f, end_f, speed):
    """Strictly increasing whole source frame indices inside [start_f, end_f)."""
    out, k = [], 0
    while True:
        f = start_f + round(k * speed)
        if f >= end_f:
            break
        if not out or f > out[-1]:
            out.append(f)
        k += 1
    return out


def build_variant(name, plan):
    cmd, graph = ["ffmpeg", "-y", "-loglevel", "error"], []
    v_labels, a_labels = [], []
    contacts = []
    out_frame = 0

    for i, (take, gain, segs) in enumerate(plan):
        cmd += ["-i", str(H / "pilot" / f"{take}.mp4")]
        take_frames = []
        seg_audio_labels = []
        shot_start_frame = out_frame

        for j, (s_f, e_f, spd, role) in enumerate(segs):
            frames = pick_frames(s_f, e_f, spd)
            if role == "contact":
                contacts.append((take, s_f, out_frame, out_frame / FPS))
            take_frames.extend(frames)
            out_frame += len(frames)

            # Re-time segment audio with atempo (preserves pitch; speed in [1.0, 2.0])
            t0, t1 = s_f / FPS, e_f / FPS
            lbl = f"as{i}_{j}"
            graph.append(
                f"[{i}:a]atrim={t0:.4f}:{t1:.4f},asetpts=PTS-STARTPTS,"
                f"atempo={spd:.4f},aresample=48000,aformat=channel_layouts=stereo[{lbl}]"
            )
            seg_audio_labels.append(f"[{lbl}]")

        # Whole-frame selection: zero frame blending, zero interpolation, zero freeze frames
        expr = "+".join(f"eq(n\\,{f})" for f in take_frames)
        graph.append(
            f"[{i}:v]select='{expr}',setpts=N/({FPS}*TB),"
            f"scale=1920:1080:flags=lanczos,setsar=1[v{i}]"
        )
        v_labels.append(f"[v{i}]")

        shot_start_ms = round((shot_start_frame / FPS) * 1000)
        graph.append(
            "".join(seg_audio_labels)
            + f"concat=n={len(seg_audio_labels)}:v=0:a=1,"
            + f"volume={gain},afade=t=in:d=0.02,adelay={shot_start_ms}:all=1[a{i}]"
        )
        a_labels.append(f"[a{i}]")

    total_s = out_frame / FPS
    fade_out = total_s - 0.35

    graph.append("".join(v_labels) + f"concat=n={len(v_labels)}:v=1:a=0[vc]")
    graph.append(f"[vc]fade=t=in:d=0.18,fade=t=out:st={fade_out:.3f}:d=0.35,format=yuv420p[v]")

    # Music at normal 1.0x speed and pitch
    score_idx = len(plan)
    cmd += ["-i", str(SCORE)]
    graph.append(
        f"[{score_idx}:a]atrim=20.0:{20.0 + total_s:.3f},asetpts=PTS-STARTPTS,"
        f"aresample=48000,aformat=channel_layouts=stereo,volume=0.42,"
        f"afade=t=in:d=0.25,afade=t=out:st={fade_out:.3f}:d=0.35[score]"
    )
    a_labels.append("[score]")

    # Hit-synced percussion/SFX on exact new contact frames
    next_idx = score_idx + 1
    hit_log = []
    for take, src_f, of, ot in contacts:
        for sfx_name, offset, g in CONTACT_SFX[take]:
            t_hit = max(0.0, ot + offset)
            cmd += ["-i", str(SFX_DIR / sfx_name)]
            lbl = f"h{next_idx}"
            graph.append(
                f"[{next_idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
                f"volume={g},adelay={round(t_hit * 1000)}:all=1[{lbl}]"
            )
            a_labels.append(f"[{lbl}]")
            hit_log.append((take, src_f, of, ot, sfx_name, t_hit))
            next_idx += 1

    # Low sub-rumble + steam hisses synced to p3 and p4 contacts
    p3_t = next(ot for take, _, _, ot in contacts if take == "p3-brace-pushback")
    p4_t = next(ot for take, _, _, ot in contacts if take == "p4-clash-retake")
    graph.append(
        f"anoisesrc=c=brown:r=48000:d={total_s:.3f}:a=0.45,lowpass=f=85,"
        f"tremolo=f=0.25:d=0.4,volume=0.26,aformat=channel_layouts=stereo[rumble]"
    )
    graph.append(
        f"anoisesrc=c=pink:r=48000:d=1.6:a=0.5,bandpass=f=3200:w=2200,"
        f"afade=t=in:d=0.08,afade=t=out:st=1.0:d=0.6,volume=0.34,"
        f"aformat=channel_layouts=stereo,adelay={round((p3_t + 0.05) * 1000)}:all=1[steam1]"
    )
    graph.append(
        f"anoisesrc=c=pink:r=48000:d=2.2:a=0.5,bandpass=f=2800:w=2400,"
        f"afade=t=in:d=0.10,afade=t=out:st=1.4:d=0.8,volume=0.36,"
        f"aformat=channel_layouts=stereo,adelay={round((p4_t + 0.05) * 1000)}:all=1[steam2]"
    )
    a_labels += ["[rumble]", "[steam1]", "[steam2]"]

    # Two-stage loudness: loudnorm to -14 LUFS, gentle gain + limiter capped <= -1.2 dBFS (0.85)
    graph.append(
        "".join(a_labels)
        + f"amix=inputs={len(a_labels)}:normalize=0:duration=first,"
        + f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,volume=1.12,alimiter=limit=0.84:level=0,"
        + f"afade=t=out:st={fade_out:.3f}:d=0.35[a]"
    )

    out = H / f"{name}.mp4"
    subprocess.run(
        cmd + [
            "-filter_complex", ";".join(graph),
            "-map", "[v]", "-map", "[a]",
            "-r", str(FPS),
            "-t", f"{total_s:.4f}",
            "-c:v", "libx264", "-crf", "17", "-preset", "medium",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            str(out),
        ],
        check=True,
    )
    print(f"=== {out.name}: {total_s:.3f} s ({out_frame} frames @ {FPS} fps) ===")
    for take, src_f, of, ot, sfx_name, t_hit in hit_log:
        print(f"  contact {take}: src_f={src_f} -> out_f={of} ({ot:.3f}s) | hit {sfx_name} @ {t_hit:.3f}s")


def main():
    for name, plan in SPECS.items():
        build_variant(name, plan)


if __name__ == "__main__":
    main()
