#!/usr/bin/env python3
"""Assemble the c-manhua (stfc) film from film/edl.json.

Every cut plays Veo take footage (hard cuts, real time, speed 1.0), punched in by `scale` around
`anchor` with Lanczos upscale + light unsharp, one shared colour pass. Code adds only: captions,
panel slam/shatter / ink / speed-line accents, 2-3 frame red-and-black impact frames, and the
soundtrack (score + licensed pack SFX + optional take ambience).

Usage:
  python -X utf8 film/assemble.py --pilot-only            # test on the pilot take (cuts c04-c06)
  python -X utf8 film/assemble.py                          # full film -> film/final.mp4 + final-strip.jpg
  python -X utf8 film/assemble.py --cuts c14,c17 --out film/_scratch/x.mp4 --no-audio
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

FILM = Path(__file__).resolve().parent
LANE = FILM.parent
REPO = LANE.parents[2]
W, H, FPS = 1920, 1080, 24
FB = W * H * 3
WORK = FILM / "_scratch" / f"work-{os.getpid()}"  # per-process so two runs never clobber each other
DEFAULT_SCORE = FILM / "music" / "score.wav"
DEFAULT_SFX = FILM / "sfx.json"
TAKE_AUDIO_GAIN = -13.0  # low ambience under score+sfx (take audio verified free of speech/music in takes.md)


# --------------------------------------------------------------------------- utils
def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
    if r.returncode != 0:
        raise RuntimeError("command failed: " + " ".join(map(str, cmd))[:300] + "\n" + (r.stderr or "")[-1500:])
    return r


def probe(path: Path):
    r = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)])
    info = json.loads(r.stdout)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    num, den = (v["r_frame_rate"].split("/") if v else ("0", "1"))
    return {
        "w": int(v["width"]) if v else 0, "h": int(v["height"]) if v else 0,
        "fps": float(num) / float(den) if v else 0.0,
        "dur": float(info["format"].get("duration", 0.0)),
        "has_audio": a is not None,
        "size": int(info["format"].get("size", 0) or 0),
    }


def font(size: int, bold: bool = True):
    for name in (("seguisb.ttf", "segoeuib.ttf", "arialbd.ttf") if bold else ("segoeui.ttf", "arial.ttf")):
        p = Path("C:/Windows/Fonts") / name
        if p.is_file():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def blend(base: np.ndarray, ov: Image.Image) -> np.ndarray:
    """Alpha-composite an RGBA PIL overlay on an HxWx3 uint8 frame; returns new HxWx3 uint8."""
    a = np.asarray(ov, dtype=np.uint16)
    if not a[..., 3].any():
        return base
    al = a[..., 3:4]
    rgb = a[..., :3]
    out = (base.astype(np.uint16) * (255 - al) + rgb * al + 127) // 255
    return out.astype(np.uint8)


# --------------------------------------------------------------------------- overlays
def caption_overlay(text: str) -> Image.Image:
    ov = layer()
    d = ImageDraw.Draw(ov)
    size = 58
    while size > 34:
        f = font(size)
        if d.textlength(text, font=f) <= W - 300:
            break
        size -= 2
    f = font(size)
    y0, y1 = H - 168, H - 64
    band = Image.new("RGBA", (W, y1 - y0), (10, 8, 8, 132))
    # soft top/bottom edge of the band
    grad = np.zeros((y1 - y0, W, 4), dtype=np.uint8)
    grad[..., :3] = (10, 8, 8)
    ramp = np.ones(y1 - y0)
    ramp[:14] = np.linspace(0, 1, 14)
    ramp[-14:] = np.linspace(1, 0, 14)
    grad[..., 3] = (spread := (132 * ramp))[:, None].astype(np.uint8)
    ov.alpha_composite(Image.fromarray(grad, "RGBA"), (0, y0))
    d = ImageDraw.Draw(ov)
    d.text((W // 2, (y0 + y1) // 2 - 2), text, font=f, fill=(246, 238, 222, 255), anchor="mm",
           stroke_width=3, stroke_fill=(12, 9, 8, 235))
    return ov


def panel_slam(j: int) -> Image.Image:
    """Frames 0-4 of a panel slamming in: shrinking black border bars, then gone."""
    margins = [170, 110, 62, 26, 0]
    m = margins[j] if 0 <= j < len(margins) else 0
    ov = layer()
    if m <= 0:
        return ov
    d = ImageDraw.Draw(ov)
    ink = (14, 10, 10, 255)
    d.rectangle([0, 0, W, m], fill=ink)
    d.rectangle([0, H - m, W, H], fill=ink)
    d.rectangle([0, 0, m, H], fill=ink)
    d.rectangle([W - m, 0, W, H], fill=ink)
    if j < 3:
        # cream inner rim + a few diagonal slash strokes as the panel lands
        r = max(3, 9 - j * 3)
        col = (238, 226, 202, 235)
        d.rectangle([m, m, W - m, H - m], outline=col, width=r)
        rng = random.Random(77)
        for k in range(6 + (3 - j) * 3):
            side = k % 4
            t = rng.random()
            ln = rng.randint(70, 190)
            if side == 0:
                x, y = int(t * W), m
                d.line([(x, y), (x + ln, y - ln)], fill=col, width=r)
            elif side == 1:
                x, y = int(t * W), H - m
                d.line([(x, y), (x - ln, y + ln)], fill=col, width=r)
            elif side == 2:
                x, y = m, int(t * H)
                d.line([(x, y), (x - ln, y + ln // 2)], fill=col, width=r)
            else:
                x, y = W - m, int(t * H)
                d.line([(x, y), (x + ln, y - ln // 2)], fill=col, width=r)
    return ov


def panel_shatter(j: int, seed: int) -> Image.Image:
    """Frames 0-9 after a hit: jagged cracks and flying shards (code-built), fading out."""
    ov = layer()
    if j > 9:
        return ov
    rng = random.Random(seed)
    cx, cy = int(W * 0.5), int(H * 0.46)
    fade = 1.0 if j < 6 else max(0.0, 1.0 - (j - 5) / 5.0)
    # cracks: jagged white lines with black ink edge, radiating from centre
    d = ImageDraw.Draw(ov)
    n_cracks = 14
    for k in range(n_cracks):
        ang = 2 * math.pi * k / n_cracks + rng.uniform(-0.12, 0.12)
        length = rng.randint(260, 900) * (0.35 + 0.16 * j)
        pts = [(cx, cy)]
        steps = 7
        for s in range(1, steps + 1):
            r = length * s / steps
            a = ang + rng.uniform(-0.10, 0.10)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a) * 0.62))
        w = max(1, int((7 - j // 2)))
        d.line(pts, fill=(12, 9, 8, int(230 * fade)), width=w + 4, joint="curve")
        d.line(pts, fill=(246, 238, 222, int(240 * fade)), width=w, joint="curve")
    # shards: cream triangles with ink outline flying outward
    for k in range(22):
        ang = rng.uniform(0, 2 * math.pi)
        dist = 120 + rng.uniform(80, 420) + j * rng.uniform(26, 58)
        sx, sy = cx + dist * math.cos(ang), cy + dist * math.sin(ang) * 0.62
        sz = rng.uniform(16, 52) * (1.0 - 0.05 * j)
        rot = rng.uniform(0, 2 * math.pi) + j * rng.uniform(-0.18, 0.18)
        tri = [(sx + sz * math.cos(rot + t * 2.2), sy + sz * 0.75 * math.sin(rot + t * 2.2)) for t in (0, 1, 2)]
        d.polygon(tri, fill=(238, 228, 206, int(235 * fade)), outline=(14, 10, 10, int(250 * fade)))
    if j <= 1:
        # bone-white flash ring at the contact
        r0 = 210 + 70 * j
        d.ellipse([cx - r0, cy - int(r0 * 0.62), cx + r0, cy + int(r0 * 0.62)], outline=(250, 244, 230, 220 - 70 * j), width=10 - 4 * j)
    return ov


def ink_splash(j: int, seed: int) -> Image.Image:
    ov = layer()
    if j > 3:
        return ov
    rng = random.Random(seed)
    d = ImageDraw.Draw(ov)
    grow = [0.55, 0.8, 1.0, 1.1][j]
    alpha = int([235, 200, 130, 70][j])
    for k in range(26):
        edge = rng.random()
        if edge < 0.5:
            x = rng.choice([rng.randint(0, 260), rng.randint(W - 260, W)])
            y = rng.randint(0, H)
        else:
            x = rng.randint(0, W)
            y = rng.choice([rng.randint(0, 120), rng.randint(H - 120, H)])
        r = int(rng.randint(10, 46) * grow)
        d.ellipse([x - r * 1.3, y - r, x + r * 1.3, y + r], fill=(12, 9, 8, alpha))
        for _ in range(3):
            rx, ry = x + int(rng.uniform(-2.2, 2.2) * r), y + int(rng.uniform(-1.6, 1.6) * r)
            rr = max(2, int(r * rng.uniform(0.12, 0.3)))
            d.ellipse([rx - rr, ry - rr, rx + rr, ry + rr], fill=(12, 9, 8, min(255, alpha + 20)))
    return ov


def speedlines(j: int, seed: int) -> Image.Image:
    ov = layer()
    if j > 4:
        return ov
    rng = random.Random(seed)
    d = ImageDraw.Draw(ov)
    alpha = [210, 170, 120, 80, 40][j]
    cx, cy = W * 0.5, H * 0.46
    for k in range(46):
        ang = rng.uniform(0, 2 * math.pi)
        r_in = rng.uniform(430, 700)
        r_out = 1300
        x0, y0 = cx + r_in * math.cos(ang), cy + r_in * 0.62 * math.sin(ang) * 1.4
        x1, y1 = cx + r_out * math.cos(ang), cy + r_out * 0.62 * math.sin(ang) * 1.4
        d.line([(x0, y0), (x1, y1)], fill=(248, 242, 228, alpha), width=rng.choice([2, 3, 4, 6]))
    return ov


RED_RAMP = [(0.0, (5, 3, 3)), (0.22, (34, 5, 7)), (0.45, (120, 11, 16)), (0.66, (184, 19, 22)),
            (0.82, (226, 52, 32)), (0.93, (242, 128, 78)), (1.0, (250, 240, 216))]


def impact_frame(base: np.ndarray, seed: int, flash: bool = True) -> np.ndarray:
    """Red-and-black ink impact frame built from the contact frame: crimson duotone with deep black ink
    shadows and bone highlights, a jagged cream burst ring, ink flecks and a thin painted frame."""
    f = base.astype(np.float32) / 255.0
    lum = 0.299 * f[..., 0] + 0.587 * f[..., 1] + 0.114 * f[..., 2]
    im = Image.fromarray((np.clip(lum, 0, 1) * 255).astype(np.uint8))
    blur = np.asarray(im.resize((W // 20, H // 20), Image.BILINEAR).resize((W, H), Image.BILINEAR), dtype=np.float32) / 255.0
    detail = lum - 0.62 * blur
    L = 0.55 * lum + 0.45 * blur
    sub = L[::4, ::4]
    p50, p93 = float(np.percentile(sub, 50)), float(np.percentile(sub, 93))
    lo = max(0.02, p50 - 0.20)
    hi = max(lo + 0.25, p93)
    t = np.clip((L - lo) / (hi - lo), 0.0, 1.0)
    t = np.clip(t + detail * 0.55, 0.0, 1.0)
    pos = np.array([p for p, _ in RED_RAMP])
    cols = np.array([c for _, c in RED_RAMP], dtype=np.float32)
    out = np.stack([np.interp(t, pos, cols[:, i]) for i in range(3)], axis=-1).astype(np.uint8)

    rng = random.Random(seed)
    cx, cy = W // 2, int(H * 0.46)
    ov = layer()
    d = ImageDraw.Draw(ov)
    # black ink spikes / flecks flung outwards
    for k in range(90):
        ang = rng.uniform(0, 2 * math.pi)
        dist = rng.uniform(160, 1080)
        x, y = cx + dist * math.cos(ang) * 1.25, cy + dist * math.sin(ang) * 0.66
        r = rng.uniform(2, 10)
        d.ellipse([x - r * 1.9, y - r, x + r * 1.9, y + r], fill=(8, 5, 5, 240))
    for k in range(26):
        ang = 2 * math.pi * k / 26 + rng.uniform(-0.06, 0.06)
        r0 = rng.uniform(150, 250)
        r1 = r0 + rng.uniform(90, 360)
        hw = rng.uniform(4, 16)
        p0 = (cx + r0 * math.cos(ang) * 1.3, cy + r0 * math.sin(ang) * 0.7)
        p1 = (cx + r1 * math.cos(ang) * 1.3 + hw, cy + r1 * math.sin(ang) * 0.7)
        p2 = (cx + r1 * math.cos(ang) * 1.3 - hw, cy + r1 * math.sin(ang) * 0.7)
        d.polygon([p0, p1, p2], fill=(8, 5, 5, 215))
    out = blend(out, ov)
    # jagged cream burst ring (annulus, so the contact stays readable inside it)
    ring = layer()
    dr = ImageDraw.Draw(ring)
    n = 44
    outer, inner = [], []
    for k in range(n):
        ang = 2 * math.pi * k / n
        ro = (270 if k % 2 == 0 else 196) + rng.uniform(-20, 20)
        ri = (150 if k % 2 == 0 else 118) + rng.uniform(-12, 12)
        outer.append((cx + ro * math.cos(ang) * 1.32, cy + ro * math.sin(ang) * 0.72))
        inner.append((cx + ri * math.cos(ang) * 1.32, cy + ri * math.sin(ang) * 0.72))
    dr.polygon(outer, fill=(250, 242, 222, 236), outline=(10, 6, 6, 255))
    dr.line(outer + [outer[0]], fill=(10, 6, 6, 255), width=9, joint="curve")
    dr.polygon(inner, fill=(0, 0, 0, 0))
    dr.line(inner + [inner[0]], fill=(10, 6, 6, 255), width=7, joint="curve")
    out = blend(out, ring)
    if flash:
        edge = layer()
        d2 = ImageDraw.Draw(edge)
        d2.rectangle([0, 0, W - 1, H - 1], outline=(10, 6, 6, 255), width=26)
        d2.rectangle([13, 13, W - 14, H - 14], outline=(250, 240, 216, 255), width=12)
        out = blend(out, edge)
    return out


# --------------------------------------------------------------------------- video render
def source_chain(cut: dict, take: dict, src_w: int, src_h: int) -> tuple[str, int]:
    """Return (ffmpeg video filter chain for crop+scale+sharpen, crop_w used for logging)."""
    scale = float(cut["scale"])
    ax, ay = cut["anchor"]
    ins = float(take.get("src_inset", 0.0) or 0.0)
    ix, iy = int(round(src_w * ins)), int(round(src_h * ins))
    w0, h0 = src_w - 2 * ix, src_h - 2 * iy
    cw = max(2, min(w0, int(round(w0 / scale / 2.0)) * 2))
    ch = max(2, min(h0, int(round(h0 / scale / 2.0)) * 2))
    x = ix + int(min(max(round(ax * w0 - cw / 2.0), 0), w0 - cw))
    y = iy + int(min(max(round(ay * h0 - ch / 2.0), 0), h0 - ch))
    chain = (f"fps={FPS},crop={cw}:{ch}:{x}:{y},{chain_scale()}")
    return chain, cw


def chain_scale():
    # one colour pass (minor eq) + Lanczos upscale + light sharpening; output packed RGB
    return ("scale=" + str(W) + ":" + str(H) + ":flags=lanczos," +
            "unsharp=5:5:0.45:5:5:0.0,eq=contrast=1.03:saturation=1.04:brightness=0.004,format=rgb24")


def iter_frames(src: Path, src_in: float, n: int, chain: str):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{src_in:.4f}", "-i", str(src), "-an", "-vf", chain,
           "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    last = None
    try:
        for i in range(n):
            data = proc.stdout.read(FB)
            if len(data) < FB:
                if last is None:
                    err = proc.stderr.read().decode("utf-8", "replace")[-800:]
                    raise RuntimeError(f"ffmpeg produced no frames for {src.name} @ {src_in}: {err}")
                yield last  # hold last good frame rather than short a cut
                continue
            last = data
            yield data
    finally:
        try:
            proc.stdout.close()
        except Exception:
            pass
        proc.wait()
        err = proc.stderr.read().decode("utf-8", "replace")
        if proc.returncode not in (0, None) and err.strip():
            print("  [ffmpeg decode warning]", err.strip()[-300:], file=sys.stderr)


class CutFX:
    def __init__(self, cut: dict, if_spec: dict | None, caption_ov: Image.Image | None):
        self.cut = cut
        self.id = cut["id"]
        self.seed = sum(ord(ch) for ch in self.id) * 17 + 5
        self.fx = list(cut.get("fx", []))
        self.if_spec = if_spec
        self.caption = caption_ov
        self._cache = {}

    def ov(self, name: str, j: int) -> Image.Image | None:
        key = (name, j)
        if key in self._cache:
            return self._cache[key]
        res = None
        if name == "panel_slam" and j <= 4:
            res = panel_slam(j)
        elif name == "panel_shatter" and j <= 9:
            res = panel_shatter(j, self.seed)
        elif name == "ink_splash" and j <= 3:
            res = ink_splash(j, self.seed)
        elif name == "speedlines" and j <= 4:
            res = speedlines(j, self.seed)
        self._cache[key] = res
        return res

    def process(self, j: int, src_frame_bytes: bytes | None, impact: np.ndarray | None):
        """Return rgb24 bytes for output frame j, or None if this frame is consumed by an impact hold."""
        if_spec = self.if_spec
        if impact is None and if_spec is not None and j == if_spec["at_frame"] and src_frame_bytes is not None:
            base = np.frombuffer(src_frame_bytes, np.uint8).reshape(H, W, 3).copy()
            return impact_frame(base, self.seed)
        if impact is not None and if_spec is not None and if_spec["at_frame"] <= j < if_spec["at_frame"] + if_spec["frames"]:
            return impact.tobytes() if (j == if_spec["at_frame"] or not self._has_overlay(j)) else self._apply(np.frombuffer(impact.tobytes(), np.uint8).reshape(H, W, 3).copy(), j).tobytes()
        if src_frame_bytes is None:
            return None
        if not self._has_overlay(j):
            return src_frame_bytes
        base = np.frombuffer(src_frame_bytes, np.uint8).reshape(H, W, 3).copy()
        return self._apply(base, j).tobytes()

    def _has_overlay(self, j: int) -> bool:
        if self.caption is not None:
            return True
        for name, lim in (("panel_slam", 4), ("panel_shatter", 9), ("ink_splash", 3), ("speedlines", 4)):
            if name in self.fx and j <= lim:
                return True
        return False

    def _apply(self, base: np.ndarray, j: int) -> np.ndarray:
        for name, lim in (("speedlines", 4), ("ink_splash", 3), ("panel_slam", 4), ("panel_shatter", 9)):
            if name in self.fx and j <= lim:
                o = self.ov(name, j)
                if o is not None:
                    base = blend(base, o)
        if self.caption is not None:
            base = blend(base, self.caption)
        return base


def render_video(edl: dict, takes_doc: dict, cut_list: list[dict], out_mp4: Path):
    take_by_id = {t["id"]: t for t in takes_doc["takes"]}
    ifs = {f["cut"]: f for f in edl.get("impact_frames", [])}
    caps = {c["id"]: caption_overlay(c["vi"]) for c in edl.get("captions", [])}
    WORK.mkdir(parents=True, exist_ok=True)
    tmp_video = WORK / "video_only.mp4"
    enc = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "5600k", "-bufsize", "11200k",
           "-pix_fmt", "yuv420p", "-profile:v", "high", "-level", "4.1", "-g", "48", "-bf", "2",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", str(tmp_video)]
    encp = subprocess.Popen(enc, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    total_frames = 0
    t0 = time.time()
    for c in cut_list:
        take = take_by_id[c["take"]]
        src = (LANE / take["source_video"]).resolve()
        pinfo = probe(src)
        chain, cw = source_chain(c, take, pinfo["w"], pinfo["h"])
        n = int(c["frames"])
        if_spec = ifs.get(c["id"])
        fx = CutFX(c, if_spec, caps.get(c.get("caption")))
        impact = None
        for j, raw in enumerate(iter_frames(src, c["src_in"], n, chain)):
            if if_spec is not None and j == if_spec["at_frame"]:
                base = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()
                impact = impact_frame(base, fx.seed)
            out = fx.process(j, raw, impact)
            if out is None:
                continue
            encp.stdin.write(out)
            total_frames += 1
        print(f"  {c['id']} {c['take']} {c['src_in']:.3f}-{c['src_out']:.3f} x{c['scale']:.2f} crop {cw}px  frames {n}  [{time.time() - t0:.1f}s]", flush=True)
    encp.stdin.close()
    err = encp.stderr.read().decode("utf-8", "replace")
    rc = encp.wait()
    if rc != 0:
        raise RuntimeError("video encode failed: " + err[-1500:])
    print(f"video-only: {tmp_video.name} frames={total_frames} ({total_frames / FPS:.3f} s)")
    return tmp_video, total_frames


# --------------------------------------------------------------------------- audio
def build_audio(edl: dict, takes_doc: dict, cut_list: list[dict], sfx_doc: dict, score: Path | None,
                t0: float, t1: float, out_wav: Path, use_take_audio: bool = True, score_offset: float = 0.0):
    """Mix score + pack SFX + take ambience for the film timeline window [t0, t1]."""
    take_by_id = {t["id"]: t for t in takes_doc["takes"]}
    pack = REPO / sfx_doc["pack"]
    total = t1 - t0
    inputs, graph, labels = [], [], []
    k = 0
    # score bed (score_offset skips leading silence in the generated track)
    if score is not None and Path(score).is_file():
        inputs += ["-i", str(score)]
        a0 = score_offset + t0
        graph.append(f"[{k}:a]apad,atrim={a0:.4f}:{a0 + total:.4f},asetpts=PTS-STARTPTS,"
                     f"aresample=48000,aformat=channel_layouts=stereo,volume={sfx_doc.get('mix', {}).get('score_gain_db', 0.0)}dB[sc]")
        labels.append("[sc]")
        k += 1
    # sfx events
    bus = float(sfx_doc.get("mix", {}).get("sfx_bus_gain_db", 0.0))
    for c in cut_list:
        cstart = c["_start"]
        for ev in sfx_doc.get("events", []):
            if ev["cut"] != c["id"]:
                continue
            f = pack / ev["file"]
            if not f.is_file():
                raise RuntimeError(f"missing sfx {f}")
            dur = probe(f)["dur"] or 1.0
            inputs += ["-i", str(f)]
            at = cstart + float(ev["at"])
            delay_ms = int(round((at - t0) * 1000))
            chain = [f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={float(ev.get('gain_db', 0.0)) + bus:.2f}dB"]
            if ev.get("fade_in"):
                chain.append(f"afade=t=in:st=0:d={float(ev['fade_in']):.3f}")
            if ev.get("fade_out"):
                fo = min(float(ev["fade_out"]), max(0.05, dur - 0.02))
                chain.append(f"afade=t=out:st={max(0.0, dur - fo):.3f}:d={fo:.3f}")
            chain.append(f"adelay={max(0, delay_ms)}|{max(0, delay_ms)}")
            graph.append(",".join(chain) + f"[e{k}]")
            labels.append(f"[e{k}]")
            k += 1
    # take ambience
    if use_take_audio:
        tbus = float(sfx_doc.get("mix", {}).get("take_bus_gain_db", 0.0))
        for c in cut_list:
            take = take_by_id[c["take"]]
            src = (LANE / take["source_video"]).resolve()
            if not probe(src)["has_audio"]:
                continue
            dur = c["frames"] / FPS
            inputs += ["-ss", f"{c['src_in']:.4f}", "-t", f"{dur:.4f}", "-i", str(src)]
            at = c["_start"]
            delay_ms = int(round((at - t0) * 1000))
            g = float(sfx_doc.get("take_audio", {}).get("per_cut", {}).get(c["id"], 0.0)) + tbus + TAKE_AUDIO_GAIN
            graph.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dur:.4f},asetpts=PTS-STARTPTS,"
                         f"volume={g:.2f}dB,afade=t=in:st=0:d=0.03,afade=t=out:st={max(0.0, dur - 0.05):.3f}:d=0.05,"
                         f"adelay={max(0, delay_ms)}|{max(0, delay_ms)}[t{k}]")
            labels.append(f"[t{k}]")
            k += 1
    if not labels:
        raise RuntimeError("no audio sources")
    if len(labels) == 1:
        graph.append(f"{labels[0]}atrim=0:{total:.4f}[mix]")
    else:
        graph.append("".join(labels) + f"amix=inputs={len(labels)}:duration=longest:normalize=0,apad,atrim=0:{total:.4f},asetpts=PTS-STARTPTS[mix]")
    WORK.mkdir(parents=True, exist_ok=True)
    script = WORK / "audio_mix.txt"
    script.write_text(";\n".join(graph), encoding="utf-8")
    premix = WORK / "premix_f32.wav"
    cmd = ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex_script", str(script), "-map", "[mix]",
           "-c:a", "pcm_f32le", "-ar", "48000", "-ac", "2", str(premix)]
    run(cmd)
    # master: linear gain to -14 LUFS + limiter at -1 dBTP (one re-measure pass)
    meas = measure_loudness(premix)
    gain_db = -14.0 - meas["I"]
    run(["ffmpeg", "-y", "-v", "error", "-i", str(premix), "-af",
         f"volume={gain_db:.2f}dB,alimiter=limit=0.80:attack=3:release=60:level=disabled,aresample=48000",  # 0.80 = -1.94 dBFS, leaves AAC overshoot below -1 dBTP
         "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(out_wav)])
    meas2 = measure_loudness(out_wav)
    print(f"audio: premix I={meas['I']:.2f} LUFS  gain {gain_db:+.2f} dB  -> master I={meas2['I']:.2f} LUFS TP={meas2['TP']:.2f} dBTP")
    return {"premix": meas, "gain_db": gain_db, "master": meas2}


def measure_loudness(path: Path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    txt = r.stderr
    tail = txt[txt.rfind("Summary:"):] if "Summary:" in txt else txt
    I = TP = None
    for line in tail.splitlines():
        s = line.strip()
        if s.startswith("I:") and I is None:
            I = float(s.split()[1])
        if s.startswith("Peak:") and TP is None:
            TP = float(s.split()[1])
    return {"I": I if I is not None else -99.0, "TP": TP if TP is not None else 0.0, "raw": tail}


def mux(video: Path, audio: Path | None, out: Path):
    out.parent.mkdir(parents=True, exist_ok=True)
    if audio is None:
        shutil.copy2(video, out)
        return
    # no -shortest: with stream copy it trims the tail video frames to the AAC stream end
    run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
         "-movflags", "+faststart", str(out)])


def make_strip(mp4: Path, jpg: Path, cols: int = 8, tile: int = 200, fps: int = 2):
    """final-strip.jpg: 2 fps tiles, 1600 px wide, timestamp on every tile."""
    WORK.mkdir(parents=True, exist_ok=True)
    info = probe(mp4)
    dur = info["dur"]
    n = max(1, int(math.ceil(dur * fps)))
    rows = int(math.ceil(n / cols))
    th = 112
    cmd = ["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"fps={fps},scale={tile}:{th}:flags=lanczos,tile={cols}x{rows}:padding=0:margin=0:color=0x14100e",
           "-frames:v", "1", "-q:v", "3", "-y", str(WORK / "strip_raw.jpg")]
    run(cmd)
    im = Image.open(WORK / "strip_raw.jpg").convert("RGB")
    d = ImageDraw.Draw(im)
    f = font(13, True)
    for i in range(n):
        r, c = divmod(i, cols)
        x, y = c * tile + 4, r * th + 3
        label = f"{i / fps:.1f}s"
        d.rectangle([x - 2, y - 1, x + 46, y + 15], fill=(12, 9, 8))
        d.text((x + 1, y), label, font=f, fill=(246, 238, 222))
    if im.size[0] != 1600:
        canvas = Image.new("RGB", (1600, im.size[1]), (20, 16, 14))
        canvas.paste(im, (0, 0))
        im = canvas
    im.save(jpg, "JPEG", quality=88, optimize=True)
    print(f"strip: {jpg.name} {im.size[0]}x{im.size[1]} tiles={n} @ {fps} fps")


# --------------------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot-only", action="store_true")
    ap.add_argument("--cuts", default="", help="comma-separated cut ids (subset, contiguous audio window)")
    ap.add_argument("--out", default="")
    ap.add_argument("--strip", default="")
    ap.add_argument("--score", default=str(DEFAULT_SCORE))
    ap.add_argument("--score-offset", type=float, default=None, help="seconds of leading silence to skip in the score")
    ap.add_argument("--no-audio", action="store_true")
    ap.add_argument("--no-take-audio", action="store_true")
    ap.add_argument("--skip-checks", action="store_true")
    a = ap.parse_args(argv)

    edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
    takes_doc = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
    sfx_doc = json.loads(DEFAULT_SFX.read_text(encoding="utf-8"))
    cuts = edl["cuts"]
    pos = 0
    for c in cuts:
        c["_start"] = pos / FPS
        c["_end"] = (pos + c["frames"]) / FPS
        pos += c["frames"]
    total = pos / FPS

    if a.pilot_only:
        sel = [c for c in cuts if c["take"] == "P"]
        out = Path(a.out) if a.out else FILM / "_scratch" / "pilot_test.mp4"
        strip = Path(a.strip) if a.strip else FILM / "_scratch" / "pilot_test-strip.jpg"
    elif a.cuts:
        ids = [x.strip() for x in a.cuts.split(",") if x.strip()]
        sel = [c for c in cuts if c["id"] in ids]
        out = Path(a.out) if a.out else WORK / "test_cuts.mp4"
        strip = Path(a.strip) if a.strip else WORK / "test_cuts-strip.jpg"
    else:
        sel = cuts
        out = Path(a.out) if a.out else FILM / "final.mp4"
        strip = Path(a.strip) if a.strip else FILM / "final-strip.jpg"

    missing = []
    for c in sel:
        t = next(x for x in takes_doc["takes"] if x["id"] == c["take"])
        p = (LANE / t["source_video"]).resolve()
        if not p.is_file():
            missing.append(f"{c['id']}:{p.name}")
    if missing:
        print("MISSING take files:", ", ".join(sorted(set(missing))), file=sys.stderr)
        return 2

    t0, t1 = sel[0]["_start"], sel[-1]["_end"]
    score = Path(a.score) if a.score and Path(a.score).is_file() else None
    score_offset = 0.0
    meta_p = DEFAULT_SCORE.parent / "score.json"
    if meta_p.is_file():
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        if meta.get("file") and (DEFAULT_SCORE.parent / meta["file"]).is_file():
            score = DEFAULT_SCORE.parent / meta["file"]
            score_offset = float(meta.get("offset_s", 0.0))
        if a.score and a.score != str(DEFAULT_SCORE) and Path(a.score).is_file():
            score = Path(a.score)
            score_offset = 0.0
    if a.score_offset is not None:
        score_offset = a.score_offset
    if a.score and score is None:
        print(f"note: score {a.score} not found -> building without score bed", file=sys.stderr)
    print(f"assemble: cuts={len(sel)} window {t0:.3f}-{t1:.3f} s ({(t1 - t0):.3f} s)  out={out}  score={score.name if score else None} (offset {score_offset:.2f} s)")
    wav = WORK / "mix.wav"
    audio = None
    if not a.no_audio:
        try:
            build_audio(edl, takes_doc, sel, sfx_doc, score, t0, t1, wav, use_take_audio=not a.no_take_audio, score_offset=score_offset)
            audio = wav
        except Exception as e:
            print("AUDIO ERROR:", e, file=sys.stderr)
            if not a.pilot_only:
                raise
    vtmp, nframes = render_video(edl, takes_doc, sel, out)
    if a.no_audio:
        shutil.copy2(vtmp, out)
    else:
        mux(vtmp, audio, out)
    info = probe(out)
    print(f"OUT {out}  {info['w']}x{info['h']} {info['fps']:.2f}fps {info['dur']:.3f}s {info['size'] / 1e6:.2f} MB audio={info['has_audio']} frames={nframes}")
    if strip and (not a.cuts or a.pilot_only or out == FILM / "final.mp4"):
        make_strip(out, strip)
    return 0


if __name__ == "__main__":
    sys.exit(main())
