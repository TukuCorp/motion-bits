"""Generate runs/ink/index.html (HyperFrames spine) from SB/beats.json.

One slot per beat at the beats.json times. A slot plays
shots/<beat>.mp4 when that file exists (copied to assets/shots/);
otherwise it shows the panel still (or the beat's ref frame when the
panel is missing) with a slow GSAP push-in. Subtitle layer comes from
SB/subtitles/subs.json (Vietnamese text, none during 33-45 s or
55-60 s); each cue sits over a per-cue bottom gradient scrim (bottom
18% of frame, faded in/out only while its cue is on screen) and the
text carries a strong dark shadow/stroke for legibility on bright
plates. Cut-to-black overlay at 4.0-4.3 s over the b01/b02 join
(the score's silence gate there; b02 fades in from black). Title
overlay at 55-60 s: crisp dark-ink text over the b12
background plate (transparent card, no black fill; written on in the
first ~1.5 s, held to 60 s). Score track: assets/score-ink.wav.

Re-run after new shots land:  python -X utf8 build_spine.py
"""
import json
import os
import re
import shutil
import subprocess

import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
SB = os.path.abspath(os.path.join(HERE, "..", ".."))
ASSETS = os.path.join(HERE, "assets")
W, H, FPS = 1920, 1080, 30


def beat_range(t):
    m = re.match(r"(\d+(?:\.\d+)?)–(\d+(?:\.\d+)?)s", t)
    return float(m.group(1)), float(m.group(2))


def still_for(beat):
    panel = os.path.join(SB, "panels", "ink", beat["id"] + ".png")
    if os.path.exists(panel):
        return panel, "panel"
    ref = os.path.join(SB, "site", "img", "ref-%s.jpg" % beat["ink"])
    return ref, "ref"


def main():
    with open(os.path.join(SB, "beats.json"), encoding="utf-8") as f:
        data = json.load(f)
    beats = data["beats"]
    os.makedirs(os.path.join(ASSETS, "stills"), exist_ok=True)
    os.makedirs(os.path.join(ASSETS, "shots"), exist_ok=True)
    os.makedirs(os.path.join(ASSETS, "fonts"), exist_ok=True)

    # font (Playball, downloaded once; Vietnamese subset in the full TTF)
    font_path = os.path.join(ASSETS, "fonts", "Playball.ttf")
    if not os.path.exists(font_path):
        subprocess.run(["curl.exe", "-s", "-o", font_path,
                        "https://fonts.gstatic.com/s/playball/v22/TK3gWksYAxQ7jbsKcj8D.ttf"],
                       check=True)

    slot_html = []
    tweens = []
    for beat in beats:
        bid = beat["id"]
        start, end = beat_range(beat["t"])
        dur = end - start
        clip_path = os.path.join(HERE, "shots", bid + ".mp4")
        if os.path.exists(clip_path):
            shutil.copyfile(clip_path, os.path.join(ASSETS, "shots", bid + ".mp4"))
            slot_html.append(
                '      <video id="slot-%s" class="clip" data-start="%g" data-duration="%g" '
                'data-track-index="0" src="assets/shots/%s.mp4" muted playsinline></video>'
                % (bid, start, dur, bid))
        else:
            src, kind = still_for(beat)
            dst = os.path.join(ASSETS, "stills", bid + ".jpg")
            img = cv2.imread(src)
            if img is None:
                raise SystemExit("still missing for %s: %s" % (bid, src))
            cv2.imwrite(dst, img, [cv2.IMWRITE_JPEG_QUALITY, 88])
            slot_html.append(
                '      <div id="slot-%s" class="clip slot" data-start="%g" data-duration="%g" '
                'data-track-index="0" data-layout-allow-overflow><img id="slot-%s-img" src="assets/stills/%s.jpg" alt=""></div>'
                % (bid, start, dur, bid, bid))
            tweens.append(
                '    tl.fromTo("#slot-%s-img", { scale: 1.0 }, { scale: 1.07, '
                'duration: %g, ease: "none" }, %g);' % (bid, dur, start))

    # subtitles (vi), none during 33-45 s or 55-60 s
    sub_html = []
    n_subs = 0
    subs_path = os.path.join(SB, "subtitles", "subs.json")
    if os.path.exists(subs_path):
        with open(subs_path, encoding="utf-8") as f:
            subs = json.load(f)
        for i, s in enumerate(subs.get("slots", [])):
            a, b = float(s["start"]), float(s["end"])
            if b <= 33 or a >= 45:
                if a < 55 and b > 45:
                    b = min(b, 55.0)
            if not (b <= 33 or (45 <= a and b <= 55)):
                continue  # overlaps a no-subtitle window: drop (per brief)
            text = (s.get("vi") or "").replace("\n", "<br>")
            n_subs += 1
            sub_html.append(
                '        <div id="scrim-%d" class="clip sub-scrim" data-start="%g" '
                'data-duration="%g" data-track-index="3" data-layout-allow-overlap></div>'
                % (i, a, b - a))
            sub_html.append(
                '        <div id="sub-%d" class="clip sub" data-start="%g" data-duration="%g">%s</div>'
                % (i, a, b - a, text))
            # Seek-safe scrim fades, inside this cue's clip window only.
            fade = min(0.25, max(0.01, (b - a) / 4.0))
            tweens.append(
                '    tl.fromTo("#scrim-%d", { opacity: 0 }, { opacity: 1, '
                'duration: %g, ease: "power2.out" }, %g);' % (i, fade, a))
            tweens.append(
                '    tl.to("#scrim-%d", { opacity: 0, duration: %g, '
                'ease: "power2.in" }, %g);' % (i, fade, b - fade))

    score_src = os.path.join(SB, "runs", "score", "score-ink.wav")
    if os.path.exists(score_src):
        shutil.copyfile(score_src, os.path.join(ASSETS, "score-ink.wav"))
        audio_html = ('    <audio id="score" data-start="0" data-duration="60" '
                      'src="assets/score-ink.wav"></audio>')
    else:
        audio_html = "    <!-- score-ink.wav not built yet -->"

    html = """<!doctype html>
<html lang="vi">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {
        font-family: "Playball";
        src: url("assets/fonts/Playball.ttf") format("truetype");
        font-weight: 400;
      }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1920px; height: 1080px; overflow: hidden; background: #000; }
      #root { position: relative; width: 1920px; height: 1080px; overflow: hidden; font-family: "Playball", cursive; }
      .slot { position: absolute; inset: 0; overflow: hidden; }
      .slot img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
      video.clip { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
      #subs { position: absolute; inset: 0; pointer-events: none; }
      .sub-scrim {
        position: absolute; left: 0; right: 0; bottom: 0; height: 18%;
        background: linear-gradient(to top, rgba(0,0,0,0.62) 0%, rgba(0,0,0,0.58) 55%, rgba(0,0,0,0.35) 80%, rgba(0,0,0,0) 100%);
      }
      .sub {
        position: absolute; left: 10%; right: 10%; bottom: 7%;
        text-align: center; color: #ffffff; font-size: 40px; line-height: 1.25;
        text-shadow: 0 2px 10px rgba(0,0,0,0.95), 0 0 4px rgba(0,0,0,0.9), 0 1px 3px rgba(0,0,0,0.95);
        -webkit-text-stroke: 1.5px rgba(0,0,0,0.85);
      }
      #cut-black { position: absolute; inset: 0; background: #000; }
      #title-card { position: absolute; inset: 0; background: transparent; }
      #title-block { position: absolute; left: 8.5%; top: 24%; width: 70%; }
      #title-rule { width: 112px; height: 3px; background: #0f6f5d; margin-bottom: 26px; }
      #title-main { width: max-content; color: #101314; font-size: 132px; line-height: 1.04; letter-spacing: 0.01em;
        text-shadow: 0 1px 26px rgba(244,242,235,0.9), 0 0 56px rgba(244,242,235,0.6); }
      #title-sub { width: max-content; color: #0b6857; font-size: 46px; letter-spacing: 0.34em; margin-top: 22px;
        font-family: "Segoe UI", "Noto Sans", sans-serif; font-weight: 600;
        text-shadow: 0 1px 12px rgba(244,242,235,0.85); }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="60" data-width="1920" data-height="1080">
__SLOTS__
      <div id="cut-black" class="clip" data-start="4" data-duration="0.3" data-track-index="1" data-layout-allow-overlap></div>
      <div id="subs" data-track-index="3" data-track-kind="captions">
__SUBS__
      </div>
      <div id="title-card" class="clip" data-start="55" data-duration="5" data-track-index="2">
        <div id="title-block">
          <div id="title-rule"></div>
          <div id="title-main">TƯỞNG GIỚI</div>
          <div id="title-sub">ĐỨA CON TRỞ VỀ</div>
        </div>
      </div>
__AUDIO__
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true });
__TWEENS__
      tl.fromTo("#title-rule", { scaleX: 0, opacity: 0 }, { scaleX: 1, opacity: 1, duration: 0.55, ease: "power2.out", transformOrigin: "0% 50%" }, 55.0);
      tl.fromTo("#title-main", { clipPath: "inset(0% 100% 0% 0%)", filter: "blur(3px)" }, { clipPath: "inset(0% 0% 0% 0%)", filter: "blur(0px)", duration: 1.35, ease: "power2.inOut" }, 55.05);
      tl.fromTo("#title-sub", { clipPath: "inset(0% 100% 0% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: 1.05, ease: "power2.inOut" }, 55.45);
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
    html = html.replace("__SLOTS__", "\n".join(slot_html))
    html = html.replace("__SUBS__", "\n".join(sub_html) if sub_html else "        <!-- no subtitle cues outside the 33-45s / 55-60s exclusions -->")
    html = html.replace("__AUDIO__", audio_html)
    html = html.replace("__TWEENS__", "\n".join(tweens))
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote index.html slots=%d subs=%d (videos: %s)" % (
        len(slot_html), n_subs,
        ", ".join(b["id"] for b in beats
                  if os.path.exists(os.path.join(HERE, "shots", b["id"] + ".mp4"))) or "none"))


if __name__ == "__main__":
    main()
