"""Cuts any film from a cut list: whole-frame trims, speed, overlapping sound, score and effects, one loudness. A film folder holds the list, not the code.

  python -X utf8 scripts/cut.py productions/x/film.cut.json                  -> the film beside the list, then its measurements
  python -X utf8 scripts/cut.py productions/x/film.cut.json --out try.mp4    somewhere else; a film that is already there is only replaced with --replace
  python -X utf8 scripts/cut.py productions/x/film.cut.json --check          measures the film that is on disk

The list is JSON; paths count from its folder. Only `out` and `shots` are required.

  out        "film.mp4"
  shots      in order, each one of
             {"take": "takes/a.mp4", "gain": 1.2, "parts": [[16, 53, 2.0], [53, 59]]}   frames 16 to 52 at double speed, then 53 to 58 at real speed
             {"black": 5}                                                               five black frames
             a shot may carry "sounds"; their `at` counts from its first frame, or from the start of part number `part` (0 is the first)
  sounds     the same for the whole film, `at` from its start: {"file": "score.wav", "from": 20, "gain": 0.4} or {"noise": "brown", "filter": "lowpass=f=90"}
             `for` seconds (default: to the end of the file or the film), `fade_in`, `fade_out`, `filter` (any ffmpeg audio filter)
             `gain` is a number, or points [[second, gain], ...] on the sound's own clock, joined by straight lines
  overlap    seconds a take's own sound rings on under the next shot (0)
  fade_in, fade_out    seconds, picture; the end fade also takes the sound (0)
  loudness, ceiling    LUFS of the whole film (-14) and the highest sample in dBFS (-1.5)
  size       [1920, 1080]

The measurements say whether the file is sound. Whether the film is good needs a person who watches it at speed with sound.
"""
import argparse, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

FPS, RATE = 24, 48000
STEREO = f"aresample={RATE},aformat=sample_fmts=fltp:channel_layouts=stereo"
FILM = {"out", "shots", "sounds", "overlap", "fade_in", "fade_out", "loudness", "ceiling", "size"}
SHOT, SOUND = {"take", "black", "gain", "parts", "sounds"}, {"file", "noise", "filter", "at", "part", "from", "for", "gain", "fade_in", "fade_out"}


class Stop(Exception):
    pass


def only(keys, allowed, where):
    if set(keys) - allowed:
        raise Stop(f"unknown setting {sorted(set(keys) - allowed)} in {where}")


def ffmpeg(*args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-y", *map(str, args)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise Stop("ffmpeg: " + r.stderr[-1500:])
    return r.stderr


def probe(path):
    """Frames of picture, seconds of sound (0 without any), seconds of the file."""
    if not Path(path).exists():
        raise Stop(f"missing file: {path}")
    r = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries", "stream=codec_type,nb_read_packets,duration:format=duration", "-of", "json", str(path)], capture_output=True, text=True, check=True)
    d = json.loads(r.stdout)
    whole = float(d["format"].get("duration", 0))
    s = {x["codec_type"]: x for x in d["streams"]}
    return int(s["video"]["nb_read_packets"]) if "video" in s else 0, float(s["audio"].get("duration", whole)) if "audio" in s else 0.0, whole


def picked(first, end, speed):
    """Whole source frames of one part: nothing is blended or invented, so a part can run at real speed or faster."""
    out, k = [], 0
    while first + round(k * speed) < end:
        out.append(first + round(k * speed))
        k += 1
    return out


def read(path):
    """The cut list with its defaults, every fault found before anything is rendered."""
    path = Path(path).resolve()
    film = json.loads(path.read_text(encoding="utf-8"))
    only(film, FILM, path.name)
    if not film.get("out") or not film.get("shots"):
        raise Stop(f"{path.name} needs out and shots")
    film = {"sounds": [], "overlap": 0, "fade_in": 0, "fade_out": 0, "loudness": -14, "ceiling": -1.5, "size": [1920, 1080], **film}
    film["out"], at, sounds = path.parent / film["out"], 0, [(0, s) for s in film["sounds"]]
    for n, shot in enumerate(film["shots"], 1):
        where = f"shot {n}"
        only(shot, SHOT, where)
        if ("take" in shot) == ("black" in shot):
            raise Stop(f"{where} needs either take or black")
        shot["starts"], shot["first"] = [at], at
        if "take" in shot:
            shot["take"] = path.parent / shot["take"]
            have, shot["heard"], _ = probe(shot["take"])
            if not shot.get("parts"):
                raise Stop(f"{where} needs parts")
            parts, last = [], 0
            for a, b, *speed in shot["parts"]:
                speed = speed[0] if speed else 1
                if not (isinstance(a, int) and isinstance(b, int) and last <= a < b <= have and speed >= 1):
                    raise Stop(f"{where}: part {[a, b, speed]} must be whole frames in rising order within the {have} frames of {shot['take'].name}, at speed 1 or more")
                parts.append((a, b, speed, picked(a, b, speed)))
                last = b
            shot["parts"], shot["starts"], shot["frames"] = parts, [], 0
            for *_, frames in parts:
                shot["starts"].append(at + shot["frames"])
                shot["frames"] += len(frames)
        elif not (isinstance(shot["black"], int) and shot["black"] > 0):
            raise Stop(f"{where}: black counts whole frames")
        else:
            shot["frames"] = shot["black"]
        for s in shot.get("sounds", []):
            if not 0 <= s.get("part", 0) < len(shot["starts"]):
                raise Stop(f"{where} has no part {s['part']}")
            sounds.append((shot["starts"][s.get("part", 0)], s))
        at += shot["frames"]
    film["frames"], film["sounds"] = at, []
    for start, s in sounds:
        only(s, SOUND, "a sound")
        if ("file" in s) == ("noise" in s):
            raise Stop("a sound needs either file or noise")
        s = {**s, "at": max(0.0, start / FPS + s.get("at", 0)), "from": s.get("from", 0)}
        room = at / FPS - s["at"]
        if "file" in s:
            s["file"] = path.parent / s["file"]
            room = min(room, probe(s["file"])[1] - s["from"])
        s["for"] = min(room, s.get("for", room))
        if s["for"] <= 0:
            raise Stop(f"a sound at {s['at']:.2f} s has nothing left to play: {s.get('file', s.get('noise'))}")
        film["sounds"].append(s)
    return film


def curve(gain):
    if not isinstance(gain, list):
        return f"volume={gain}"
    text = str(gain[-1][1])
    for (t0, g0), (t1, g1) in reversed(list(zip(gain, gain[1:]))):
        if t1 > t0:  # two points on one second make a step
            text = f"if(lt(t,{t1}),{g0}+({g1 - g0})*(t-{t0})/{t1 - t0},{text})"
    return f"volume='{text}':eval=frame"


def fades(s, length):
    return (f",afade=t=in:d={s['fade_in']}" if s.get("fade_in") else "") + (f",afade=t=out:st={length - s['fade_out']:.4f}:d={s['fade_out']}" if s.get("fade_out") else "")


def later(seconds):
    return f"adelay={round(seconds * RATE)}S:all=1"


def mix(film, wav):
    """Every sound on one track of exactly the film's length."""
    total = film["frames"] / FPS
    inputs, graph, tracks = [], [f"anullsrc=r={RATE}:cl=stereo:d={total:.5f}[base]"], ["[base]"]

    def track(chain):
        graph.append(f"{chain}[t{len(tracks)}]")
        tracks.append(f"[t{len(tracks)}]")
    for n, shot in enumerate(film["shots"]):
        if not shot.get("heard") or not shot.get("gain", 1):
            continue
        k, pieces = len(inputs), []
        inputs.append(shot["take"])
        for j, (a, _, speed, frames) in enumerate(shot["parts"]):
            # Cut to the length of the picked frames, not of the source part, or sound slides away from picture by up to a frame per part.
            long = len(frames) / FPS
            ring = max(0.0, min(film["overlap"], shot["heard"] - a / FPS - long * speed)) if j == len(shot["parts"]) - 1 else 0.0
            graph.append(f"[{k}:a]atrim={a / FPS:.5f}:{a / FPS + (long + ring) * speed:.5f},asetpts=PTS-STARTPTS{f',atempo={speed}' if speed != 1 else ''},{STEREO},apad,atrim=0:{long + ring:.5f}[p{n}_{j}]")
            pieces.append(f"[p{n}_{j}]")
        long = shot["frames"] / FPS
        track("".join(pieces) + f"concat=n={len(pieces)}:v=0:a=1,volume={shot.get('gain', 1)},afade=t=in:d=0.02" + (f",afade=t=out:st={long:.4f}:d={ring:.4f}" if ring else "") + f",{later(shot['first'] / FPS)}")
    for s in film["sounds"]:
        if "file" in s:
            source = f"[{len(inputs)}:a]atrim={s['from']}:{s['from'] + s['for']:.5f},asetpts=PTS-STARTPTS"
            inputs.append(s["file"])
        else:
            source = f"anoisesrc=c={s['noise']}:r={RATE}:d={s['for']:.5f}:a=0.5:seed=1"
        track(source + (f",{s['filter']}" if s.get("filter") else "") + f",{STEREO},{curve(s.get('gain', 1))}{fades(s, s['for'])},{later(s['at'])}")
    graph.append("".join(tracks) + f"amix=inputs={len(tracks)}:normalize=0:duration=first,loudnorm=I={film['loudness']}:TP=-1.5:LRA=11,{STEREO},apad,atrim=0:{total:.5f}[a]")
    ffmpeg(*[x for f in inputs for x in ("-i", f)], "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "pcm_f32le", wav)


def loudness(path, chain=""):
    text = ffmpeg("-i", path, "-vn", "-af", f"{chain}ebur128=peak=true", "-f", "null", "-").rsplit("Summary:", 1)[1]
    return tuple(float(re.search(rf"{k}:\s+(-?[\d.]+|-?inf)", text)[1]) for k in ("I", "Peak"))


def level(film, wav):
    """Gain and limiter that land the mix on its loudness: the limiter takes some away again, so ask up to five times."""
    db = 0.0
    for _ in range(5):
        chain = f"volume={db:.2f}dB,alimiter=limit={10 ** (film['ceiling'] / 20):.4f}:level=0,"
        now = loudness(wav, chain)[0]
        if now < -60 or abs(film["loudness"] - now) <= 0.1:  # under -60 the film is silent on purpose
            break
        db += film["loudness"] - now
    else:
        raise Stop(f"the sound stays at {now} LUFS under a ceiling of {film['ceiling']} dBFS; raise ceiling or lower loudness")
    return chain


def pick(parts):
    """ffmpeg's select for these frames, as a balanced tree of ranges: a long flat sum overflows its parser."""
    runs = []
    for f in (f for *_, frames in parts for f in frames):
        if runs and runs[-1][1] == f - 1:
            runs[-1][1] = f
        else:
            runs.append([f, f])
    tree = [f"between(n\\,{a}\\,{b})" for a, b in runs]
    while len(tree) > 1:
        tree = [f"({'+'.join(tree[i:i + 2])})" for i in range(0, len(tree), 2)]
    return f"trim=end_frame={runs[-1][1] + 1},select='{tree[0]}'"


def build(film, out):
    (w, h), total = film["size"], film["frames"] / FPS
    with tempfile.TemporaryDirectory() as t:
        wav, part = Path(t) / "mix.wav", Path(t) / "film.mp4"
        mix(film, wav)
        sound = level(film, wav)
        takes = [s for s in film["shots"] if "take" in s]
        graph, k = [], 0
        for n, shot in enumerate(film["shots"]):
            if "take" in shot:
                graph.append(f"[{k}:v]fps={FPS},{pick(shot['parts'])},setpts=N/({FPS}*TB),scale={w}:{h}:flags=lanczos,setsar=1,format=yuv420p[v{n}]")
                k += 1
            else:
                graph.append(f"color=c=black:s={w}x{h}:r={FPS},trim=end_frame={shot['frames']},setsar=1,format=yuv420p[v{n}]")
        end = f":st={total - film['fade_out']:.4f}:d={film['fade_out']}"
        graph.append("".join(f"[v{n}]" for n in range(len(film["shots"]))) + f"concat=n={len(film['shots'])}:v=1:a=0" + (f",fade=t=in:d={film['fade_in']}" if film["fade_in"] else "") + (f",fade=t=out{end}" if film["fade_out"] else "") + "[v]")
        graph.append(f"[{k}:a]{sound}{f'afade=t=out{end}' if film['fade_out'] else 'anull'}[a]")
        ffmpeg(*[x for s in takes for x in ("-i", s["take"])], "-i", wav, "-filter_complex", ";".join(graph), "-map", "[v]", "-map", "[a]", "-frames:v", film["frames"],
               "-r", FPS, "-c:v", "libx264", "-crf", 17, "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", part)
        shutil.move(str(part), out)


def check(film, path):
    """What a file can show: length of picture and sound, loudness, and every black, frozen or silent stretch from 0.3 s."""
    have, heard, _ = probe(path)
    lufs, peak = loudness(path)
    log = ffmpeg("-i", path, "-vf", "blackdetect=d=0.3:pix_th=0.10,freezedetect=n=0.003:d=0.3", "-af", "silencedetect=n=-50dB:d=0.3", "-f", "null", "-")
    gaps = {k: [round(float(x), 2) for x in re.findall(rf"{word}[:=]\s*([\d.]+)", log)] for k, word in (("black", "black_start"), ("frozen", "freeze_start"), ("silent", "silence_start"))}
    faults = []
    if have != film["frames"]:
        faults.append(f"{have} frames, the list has {film['frames']}")
    if heard < film["frames"] / FPS - 0.15:
        faults.append(f"sound stops at {heard:.2f} s of {film['frames'] / FPS:.2f} s")
    if abs(lufs - film["loudness"]) > 0.5 and lufs > -60:
        faults.append(f"{lufs} LUFS, the list asks for {film['loudness']}")
    return {"film": str(path), "frames": have, "seconds": round(have / FPS, 3), "sound_seconds": round(heard, 2), "lufs": lufs, "peak": peak, "gaps_from": gaps,
            "cuts": [round(s["first"] / FPS, 3) for s in film["shots"][1:]], "faults": faults}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("list"); p.add_argument("--out"); p.add_argument("--replace", action="store_true"); p.add_argument("--check", action="store_true")
    a = p.parse_args(argv)
    try:
        film = read(a.list)
        out = Path(a.out).resolve() if a.out else film["out"]
        if not a.check:
            if out.exists() and not a.replace:
                raise Stop(f"{out.name} is already there; use --out for a new file, or --replace")
            build(film, out)
        r = check(film, out)
        print(json.dumps(r))
        return 1 if r["faults"] else 0
    except (Stop, ValueError) as e:
        print(json.dumps({"stopped": str(e)}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
