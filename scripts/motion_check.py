"""Motion check for a take, from frames only (nobody hears or watches it here).

  python -X utf8 motion_check.py motion clip.mp4                                 -> held frames, still stretches, jumps, camera drift, where to look
  python -X utf8 motion_check.py sheet clip.mp4 out.jpg START END FPS [x,y,w,h]  -> labelled frames; the crop is in fractions of the frame
  python -X utf8 motion_check.py join a.mp4 A_LAST b.mp4 B_FIRST out.mp4         -> a.mp4 up to frame A_LAST, then b.mp4 from frame B_FIRST
"""
import json, math, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw

FPS = 24


def frames(clip, w=640, h=360):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(clip), "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def step(a, b):
    return float(np.abs(a.astype(np.int16) - b).mean())


def runs(flags, least):
    out, at = [], 0
    while at < len(flags):
        end = at
        while end < len(flags) and flags[end]:
            end += 1
        if end - at >= least:
            out.append({"from": round(at / FPS, 2), "to": round(end / FPS, 2)})
        at = max(end, at + 1)
    return out


def evenly(orb, g):
    """At most 12 corners per 40 px square, or a detailed figure outvotes the plain backdrop."""
    seen, keep = {}, []
    for k in sorted(orb.detect(g, None), key=lambda k: -k.response):
        c = (int(k.pt[0] // 40), int(k.pt[1] // 40))
        seen[c] = seen.get(c, 0) + 1
        if seen[c] <= 12:
            keep.append(k)
    return orb.compute(g, keep)


def drift(a, b):
    """Camera change between two 640x360 frames, [right, down, zoom], from matched corners; moving bodies and water drop out as outliers. None if too few agree."""
    orb = cv2.ORB_create(8000, fastThreshold=5)
    (ka, da), (kb, db) = (evenly(orb, cv2.cvtColor(x, cv2.COLOR_RGB2GRAY)) for x in (a, b))
    m = [] if da is None or db is None else cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(da, db)
    if len(m) < 20:
        return None
    M, ok = cv2.estimateAffinePartial2D(np.float32([ka[k.queryIdx].pt for k in m]), np.float32([kb[k.trainIdx].pt for k in m]), ransacReprojThreshold=2)
    if M is None or ok.sum() < 20:
        return None
    x, y = M @ np.array([320, 180, 1]) - (320, 180)  # how far the middle of the picture moved
    return [round(float(x), 1), round(float(y), 1), round(float(np.hypot(M[0, 0], M[1, 0])), 3)]


def motion(f):
    """Step i is the mean change from frame i to i+1 in grey levels. A calm 720p take shimmers at 0.15 to 0.6, so 'still' is under 0.5 for a quarter second.
    It averages the whole picture: people who freeze while water or a cape moves do not show up here, so look at the sheet too."""
    d = np.array([step(f[i], f[i + 1]) for i in range(len(f) - 1)])
    jumps = []
    for i, x in enumerate(d):
        near = float(np.median(np.r_[d[max(0, i - 12):i], d[i + 1:i + 13]]))
        if x > 3 and x > 4 * near:
            jumps.append({"at": round((i + 1) / FPS, 2), "step": round(float(x), 1), "around_it": round(near, 1)})
    # A hand can jump while the whole picture hardly changes, so also name the squares (40 px of 640) that change most in one step.
    t = [np.abs(f[i + 1].astype(np.int16) - f[i]).mean(2).reshape(9, 40, 16, 40).mean((1, 3)) for i in range(len(d))]
    top = sorted(((float(x.max()), i, divmod(int(x.argmax()), 16)) for i, x in enumerate(t)), reverse=True)[:5]
    return {"frames": len(f), "median_step": round(float(np.median(d)), 2), "step_by_second": [round(float(np.median(d[s:s + FPS])), 2) for s in range(0, len(d), FPS)],
            "repeated_frames": int((d < 0.1).sum()), "still": runs(d < 0.5, 6), "jumps": jumps, "camera": [drift(f[0], f[i]) for i in [*range(FPS, len(f), FPS), len(f) - 1]],
            "look_at": [{"at": round((i + 1) / FPS, 2), "step": round(v), "x": round((c + 0.5) / 16, 2), "y": round((r + 0.5) / 9, 2)} for v, i, (r, c) in top]}


def sheet(clip, out, start, end, fps, crop=None):
    """Tiles are 640 px wide, three across, taken from the full 1280x720 picture so a crop stays sharp."""
    f = frames(clip, 1280, 720)
    x, y, w, h = (round(v * s) for v, s in zip(crop or (0, 0, 1, 1), (1280, 720, 1280, 720)))
    pick = [i for i in (round((start + k / fps) * FPS) for k in range(round((end - start) * fps) + 1)) if i < len(f)]
    th = round(640 * h / w)
    s = Image.new("RGB", (3 * 640, math.ceil(len(pick) / 3) * th))
    for k, i in enumerate(pick):
        im = Image.fromarray(f[i][y:y + h, x:x + w]).resize((640, th), Image.LANCZOS)
        ImageDraw.Draw(im).text((8, 6), f"{i / FPS:.2f}  f{i}", fill="#fff", stroke_width=3, stroke_fill="#000", font_size=22)
        s.paste(im, (k % 3 * 640, k // 3 * th))
    s.save(out, quality=86)
    return {"sheet": str(out), "frames": len(pick)}


def join(a, last, b, first, out):
    """A take that opens on the other's last picture shows that picture twice; B_FIRST 1 drops the copy."""
    fa, fb = frames(a)[:last + 1], frames(b)
    cut, total = (last + 1) / FPS, (last + 1 + len(fb) - first) / FPS
    g = (f"[0:v]trim=end_frame={last + 1},setpts=PTS-STARTPTS,scale=1280:720,setsar=1[v0];[1:v]trim=start_frame={first},setpts=PTS-STARTPTS,scale=1280:720,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v];"
         f"[0:a]atrim=0:{cut:.4f},asetpts=PTS-STARTPTS,afade=t=out:st={cut - 0.03:.4f}:d=0.03,apad=whole_dur={cut:.4f}[a0];[1:a]atrim={first / FPS:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03[a1];[a0][a1]concat=n=2:v=0:a=1,apad,atrim=0:{total:.4f}[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(a), "-i", str(b), "-filter_complex", g, "-map", "[v]", "-map", "[a]", "-r", str(FPS), "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(out)], check=True)
    n = [step(fb[i], fb[i + 1]) for i in range(first, first + 12)]
    return {"out": str(out), "join_at": round(cut, 2), "step_over_join": round(step(fa[-1], fb[first]), 2), "step_to_b0": round(step(fa[-1], fb[0]), 2),
            "median_step_before": round(float(np.median([step(fa[i], fa[i + 1]) for i in range(-13, -1)])), 2), "median_step_after": round(float(np.median(n)), 2),
            "camera": drift(fa[-1], fb[first]), "colour_shift_rgb": [round(float(x), 1) for x in (fb[first].astype(float) - fa[-1]).mean((0, 1))]}


if __name__ == "__main__":
    c, a = sys.argv[1], sys.argv[2:]
    if c == "motion":
        r = motion(frames(a[0]))
    elif c == "sheet":
        r = sheet(a[0], a[1], *map(float, a[2:5]), [float(v) for v in a[5].split(",")] if len(a) > 5 else None)
    else:
        r = join(a[0], int(a[1]), a[2], int(a[3]), a[4])
    print(json.dumps(r))
