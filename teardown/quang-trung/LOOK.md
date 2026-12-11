# Look teardown: "Quang Trung Đại Phá Mãn Thanh – Phần 1" (Việt Sử Kiêu Hùng)

Source: https://youtu.be/oW6MrlwbT_o (VERIFIED, yt-dlp metadata). Local: `source/quang-trung/source.mp4` (git-ignored).
Credits CLAIMED in the description: illustrators + FX animators + sound; music EMVN/Epidemic Sound. Rights: look reference only; we copy no frames, script or characters.

## Media facts (VERIFIED, ffprobe/ffmpeg)
| | |
|---|---|
| Size / fps | 1920x1080, 30 fps (VP9 download), 16:9 |
| Duration | 550.7 s |
| Hard cuts (scene>0.3) | **12 in 551 s** (median shot 13.9 s; longest 214 s). Cuts cluster at 320-375 s and 470-490 s. |
| Loudness | -12.1 LUFS, LRA 8.8 LU: dialogue + score, no silence |
| Evidence strips | `contact-20s.jpg`, `contact-first90-3s.jpg`, `strip-320-380.jpg`, `strip-440-510.jpg` (all viewed) |

## What the look is (VERIFIED from frames)
- **Painterly semi-realistic illustration**, not ink-wash: soft digital oil/matte-painting rendering, visible brush texture on fur, armor, cloth.
- **Chiaroscuro interiors:** near-black room (#06090c-ish), one warm torch/lamp pool (amber), faces rim-lit, heavy vignette, deep blue-teal shadows. Gold-ochre scroll/map as the one bright rectangle.
- **Exteriors:** desaturated fog/ash greens and greys, army as repeating small figures under yellow banners; storm sky with lightning; later a salmon/orange fire palette (arrows, explosions, burning ships).
- **Characters:** 3/4 and profile busts, heavy armor detail, stern faces. **Name tag:** each hero's first appearance gets a small calligraphic glowing name sticker beside the head.
- **Lower-third / cards:** white condensed-serif verse card (4 lines) on pure black near the end; channel roundel logo on black at start; disclaimer card first.

## Motion grammar (VERIFIED visually; magnitudes UNVERIFIED, estimated)
1. **Held painted tableau + slow camera.** Interior dialogue shots are 8-30 s on one painting with a 2-6% push-in or slow lateral drift. Characters barely move (breath, blink, head turn on a couple of shots).
2. **2.5D parallax on layered paintings:** fog banks drifting, banners waving, rider silhouette with cloak/ribbons flapping, smoke and embers drifting. Foreground figures slide as one layer.
3. **Animated FX beats** (only in the climax, 470-510 s): fire-ship explosion, flying bodies, volley of burning arrows (flat salmon field), burning fleet. Cut density rises here (a cut every 1-3 s) and the palette flips from cold dark to hot orange.
4. **Lightning flicker** as a lighting animation on night wides (frame-to-frame brightness pulses).
5. **Rhythm:** quiet 14 s medians for dialogue, accelerating cuts into a climax, then a hold on a verse card.

## What this means for us (translation to the free/credit route)
| Reference device | Our route |
|---|---|
| Dark torch interior tableau + push-in | NB3 painterly still, 2.5D parallax push-in in ffmpeg/HyperFrames (0 cr) |
| Fog/army/banner wide | NB3 layered stills (sky, mid, fg army) + parallax + drifting fog layer (0 cr) |
| Fire/arrow/explosion FX | Veo 3.1 Lite F2V hero takes (10 cr per 8 s) |
| Lightning flicker | Brightness-curve overlay in ffmpeg (0 cr) |
| Name-tag sticker | SVG calligraphy overlay, written on (0 cr) |
| Verse card | Lục bát subtitle card (v8 `build_subs.py` pattern) |
