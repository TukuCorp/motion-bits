"""Cuts the 30 s film from the Veo takes: hard picture cuts, sound that overlaps each cut, a low rumble underneath, 1080p.

  python -X utf8 productions/son-thuy/i-v9-look/cut.py   -> film.mp4 beside this file
"""
import json, subprocess
from pathlib import Path

H = Path(__file__).resolve().parent
FPS, TAKE = 24, 8.0
TAIL = 0.6  # each take's sound rings on this long under the next shot, so the roar never drops out at a cut


def main():
    cuts = json.loads((H / "cut.json").read_text(encoding="utf-8"))  # [{"take", "from", "to", "gain"}], times in seconds of the take
    n, at = len(cuts), 0.0
    cmd, graph = ["ffmpeg", "-y", "-loglevel", "error"], []
    for i, c in enumerate(cuts):
        cmd += ["-i", str(H / "takes" / f"{c['take']}.mp4")]
        first, frames = round(c["from"] * FPS), round((at + c["to"] - c["from"]) * FPS) - round(at * FPS)  # whole frames, so no shot loses one
        d, tail = c["to"] - c["from"], min(TAIL, TAKE - c["to"])
        graph.append(f"[{i}:v]fps={FPS},trim=start_frame={first}:end_frame={first + frames},setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,setsar=1[v{i}]")
        ring = f",afade=t=out:st={d:.3f}:d={tail:.3f}" if tail > 0 else ""
        graph.append(f"[{i}:a]atrim={c['from']}:{c['to'] + tail:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                     f"volume={c.get('gain', 1)},afade=t=in:d=0.04{ring},adelay={round(at * 1000)}:all=1[a{i}]")
        at += d
    end = at - 0.8
    graph.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[vc]")
    graph.append(f"[vc]fade=t=in:d=0.4,fade=t=out:st={end:.3f}:d=0.8,format=yuv420p[v]")
    graph.append(f"anoisesrc=c=brown:r=48000:d={at:.3f}:a=0.5,lowpass=f=90,tremolo=f=0.2:d=0.5,volume=0.35,aformat=channel_layouts=stereo[r]")
    graph.append("".join(f"[a{i}]" for i in range(n)) + f"[r]amix=inputs={n + 1}:normalize=0:duration=longest,"
                 f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.65:level=0,afade=t=out:st={end:.3f}:d=0.8[a]")
    out = H / "film.mp4"
    subprocess.run(cmd + ["-filter_complex", ";".join(graph), "-map", "[v]", "-map", "[a]", "-t", f"{at:.3f}", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    print(out, f"{at:.2f} s")


if __name__ == "__main__":
    main()
