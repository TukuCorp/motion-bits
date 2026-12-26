"""Cuts the 30 s film from the Veo takes: hard cuts, the takes' own sound levelled, a low rumble underneath, 1080p.

  python -X utf8 productions/son-thuy/i-v9-look/cut.py   -> film.mp4 beside this file
"""
import json, subprocess
from pathlib import Path

H = Path(__file__).resolve().parent
FPS, FADE = 24, 0.12


def main():
    cuts = json.loads((H / "cut.json").read_text(encoding="utf-8"))  # [{"take", "from", "to", "gain"}], times in seconds of the take
    total = sum(c["to"] - c["from"] for c in cuts)
    cmd, graph = ["ffmpeg", "-y", "-loglevel", "error"], []
    for i, c in enumerate(cuts):
        cmd += ["-i", str(H / "takes" / f"{c['take']}.mp4")]
        d = c["to"] - c["from"]
        graph.append(f"[{i}:v]trim={c['from']}:{c['to']},setpts=PTS-STARTPTS,fps={FPS},scale=1920:1080:flags=lanczos,setsar=1[v{i}]")
        graph.append(f"[{i}:a]atrim={c['from']}:{c['to']},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={c.get('gain', 1)},"
                     f"afade=t=in:d={FADE},afade=t=out:st={d - FADE}:d={FADE}[a{i}]")
    n = len(cuts)
    graph.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[vc][ac]")
    graph.append(f"[vc]fade=t=in:d=0.4,fade=t=out:st={total - 0.8}:d=0.8,format=yuv420p[v]")
    graph.append(f"anoisesrc=c=brown:r=48000:d={total}:a=0.5,lowpass=f=90,tremolo=f=0.2:d=0.5,volume=0.35,aformat=channel_layouts=stereo[r]")
    graph.append(f"[ac][r]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,afade=t=out:st={total - 0.8}:d=0.8[a]")
    out = H / "film.mp4"
    subprocess.run(cmd + ["-filter_complex", ";".join(graph), "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    print(out, f"{total:.2f} s")


if __name__ == "__main__":
    main()
