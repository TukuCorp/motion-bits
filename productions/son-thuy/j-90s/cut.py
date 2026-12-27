"""Cuts the 15 s pilot from the 10 s Omni takes: hard cuts, overlapping elemental audio,
instrumental score, hit-synced drums/SFX, 1080p 24 fps, normalized near -14 LUFS.

  python -X utf8 productions/son-thuy/j-90s/cut.py   -> pilot.mp4 beside this file
"""
import json
import subprocess
from pathlib import Path

H = Path(__file__).resolve().parent
ROOT = H.parents[2]
FPS, TAKE, TAIL = 24, 10.0, 0.5

SCORE = ROOT / "productions/son-thuy/c-manhua/film/music/candA-Mountain-Flood.wav"
SFX_DIR = ROOT / "productions/tuong-gioi-storyboard/v11/audio/sfx"

# Hit-synced percussion & elemental SFX: (filename, pilot_time_s, gain)
HITS = [
    ("stomp.wav", 1.18, 0.95),     # Shot 21: Son Tinh magma fist slams wet limestone
    ("boom.wav", 1.22, 0.70),      # Shot 21: bedrock fissure eruption
    ("whoosh.wav", 5.15, 0.90),    # Shot 23: Thuy Tinh whips heavy water blade
    ("hit.wav", 5.25, 0.55),       # Shot 23: crack of the water whip
    ("boom.wav", 7.58, 0.95),      # Shot 24: wave slams Son Tinh's crossed forearms
    ("hit.wav", 7.62, 0.75),       # Shot 24: stone skid + impact weight
    ("boom.wav", 10.05, 1.00),     # Shot 25: wave smashes magma ridge
    ("gong.wav", 10.08, 0.45),     # Shot 25: epic clash accent
    ("thunder.wav", 10.20, 0.65),  # Shot 25: steam-and-lava sky burst
    ("thunder.wav", 14.35, 0.55),  # Shot 26: storm lightning inside steam curtain
]


def main():
    cuts = json.loads((H / "cut.json").read_text(encoding="utf-8"))
    n, at = len(cuts), 0.0
    cmd, graph = ["ffmpeg", "-y", "-loglevel", "error"], []

    # Video + overlapping native take audio
    for i, c in enumerate(cuts):
        cmd += ["-i", str(H / "pilot" / f"{c['take']}.mp4")]
        first = round(c["from"] * FPS)
        frames = round((at + c["to"] - c["from"]) * FPS) - round(at * FPS)
        d = c["to"] - c["from"]
        tail = min(TAIL, TAKE - c["to"])
        graph.append(
            f"[{i}:v]fps={FPS},trim=start_frame={first}:end_frame={first + frames},"
            f"setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,setsar=1[v{i}]"
        )
        ring = f",afade=t=out:st={d:.3f}:d={tail:.3f}" if tail > 0 else ""
        graph.append(
            f"[{i}:a]atrim={c['from']:.3f}:{c['to'] + tail:.3f},asetpts=PTS-STARTPTS,"
            f"aresample=48000,aformat=channel_layouts=stereo,volume={c.get('gain', 1.0)},"
            f"afade=t=in:d=0.04{ring},adelay={round(at * 1000)}:all=1[a{i}]"
        )
        at += d

    end = at - 0.5
    graph.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[vc]")
    graph.append(f"[vc]fade=t=in:d=0.25,fade=t=out:st={end:.3f}:d=0.5,format=yuv420p[v]")

    mix_labels = [f"[a{i}]" for i in range(n)]

    # Instrumental battle score (no vocals)
    score_idx = n
    cmd += ["-i", str(SCORE)]
    graph.append(
        f"[{score_idx}:a]atrim=20.0:{20.0 + at:.3f},asetpts=PTS-STARTPTS,"
        f"aresample=48000,aformat=channel_layouts=stereo,volume=0.42,"
        f"afade=t=in:d=0.3,afade=t=out:st={end:.3f}:d=0.5[score]"
    )
    mix_labels.append("[score]")

    # Hit-synced drums & elemental SFX
    for j, (fname, t_hit, gain) in enumerate(HITS):
        idx = score_idx + 1 + j
        cmd += ["-i", str(SFX_DIR / fname)]
        graph.append(
            f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"volume={gain},adelay={round(t_hit * 1000)}:all=1[h{j}]"
        )
        mix_labels.append(f"[h{j}]")

    # Low-end storm/magma sub-rumble + scalding steam hiss on the two steam bursts
    graph.append(
        f"anoisesrc=c=brown:r=48000:d={at:.3f}:a=0.45,lowpass=f=85,"
        f"tremolo=f=0.25:d=0.4,volume=0.28,aformat=channel_layouts=stereo[rumble]"
    )
    graph.append(
        "anoisesrc=c=pink:r=48000:d=2.2:a=0.5,bandpass=f=3200:w=2200,"
        "afade=t=in:d=0.12,afade=t=out:st=1.4:d=0.8,volume=0.35,"
        "aformat=channel_layouts=stereo,adelay=7650:all=1[steam1]"
    )
    graph.append(
        "anoisesrc=c=pink:r=48000:d=3.6:a=0.5,bandpass=f=2800:w=2400,"
        "afade=t=in:d=0.15,afade=t=out:st=2.4:d=1.2,volume=0.38,"
        "aformat=channel_layouts=stereo,adelay=10150:all=1[steam2]"
    )
    mix_labels += ["[rumble]", "[steam1]", "[steam2]"]

    graph.append(
        "".join(mix_labels)
        + f"amix=inputs={len(mix_labels)}:normalize=0:duration=first,"
        + f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,volume=1.18,alimiter=limit=0.89:level=0,"
        + f"afade=t=out:st={end:.3f}:d=0.5[a]"
    )

    out = H / "pilot.mp4"
    subprocess.run(
        cmd + [
            "-filter_complex", ";".join(graph),
            "-map", "[v]", "-map", "[a]",
            "-t", f"{at:.3f}",
            "-c:v", "libx264", "-crf", "17", "-preset", "medium",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            str(out),
        ],
        check=True,
    )
    print(f"{out} {at:.2f} s ({len(cuts)} takes, {len(HITS)} hits)")


if __name__ == "__main__":
    main()
