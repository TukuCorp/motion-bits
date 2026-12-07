# hbt-s10 NOTES — Tưởng Giới — Bảng Tên & Credit (final Shot 10)

Date: 2026-12-07 (+07). Work folder: `productions/tuong-gioi-haibatrung/shots/s10/`.
Files: `index.html`, `scene.js` (283 lines), `s10.mp4`, `sheet.jpg`, `frames/start.png|mid.png|end.png`.

## Render

Full render (144 frames, stills included):

```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s10 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s10/s10.mp4 --stills
```

Renderer output: `rendered: .../s10.mp4  6.000s  1920x1080 @ 24/1  frames=144`

Iteration loop: `--only-stills` first, inspected `sheet.jpg` and `frames/mid.png` against
`teardown/hai-ba-trung/contact.jpg` ref #01 (Vinamation logo on warm paper) and ref #20
(white credit typography on black), fixed the emblem over 2 still rounds (sun rays read as
thorns → wide bases tucked under the ring; tortoise legs detached → radial flippers tucked
under the shell; straight shell stripe → tapered segmented centre scutes with curved flank
tones; googly head → elongated head, small side-set eyes), then rendered the full MP4 and
verified extra phases with ffmpeg frame grabs at t=1.2 s (painting-on), t=3.9 s (dissolve),
t=5.0 s (full credits).

## ffprobe (verified on the delivered file)

- Format: mov,mp4 — duration **6.000000 s**, size 413,875 bytes, overall bitrate ~551.8 kb/s
- Video: h264 High, **1920×1080**, yuv420p, **r_frame_rate 24/1**, duration 6.000000 s, **nb_frames=144**
- Audio: aac LC, 48000 Hz, stereo, duration 6.000000 s (silent bed from the render contract)

## Shot structure (deterministic `window.renderAt(t)`, no Math.random; static camera)

- **0.0–0.6 s Fade from black** onto the warm parchment card (`#FBF5D9`) with double rule
  border (olive `#484A31` outer, gold inner, crimson corner diamonds) and short Đông Sơn
  `drawMeanderBand` strips along the top/bottom rules. `drawCornerBadge` on the card.
- **0.4–2.6 s Emblem paints on** beside the title: 14 alternating crimson/gold sun rays
  revealed clockwise, gold ring + crimson hairline sweep as arcs, dotted rim, inner disc,
  then the top-down Đông Sơn sun-tortoise (crimson/gold cel tones, tapered centre scute
  plates with spiral motifs, cream rim-light, flippers/head/tail) and detail pass.
- **0.9–2.6 s Title lines in** (whole-line fades with a small rise — never per-character):
  bold crimson serif `TƯỞNG GIỚI` (Times New Roman first per the s01 glyph lesson, NFC
  normalized, `letterSpacing` forced to 0px), growing gold rule, gold-brown serif subtitle
  `ĐỨA CON TRỞ VỀ`, crimson meander band beneath. Static hold to 3.4 s.
- **3.4–4.4 s Gentle dissolve** to pitch black (badge buried under the black — omitted on
  credits, per brief). **3.9–4.7 s credit fade-in**, white sans-serif centred block:
  `Chuyển thể từ tiểu thuyết của Nhất Quang` / `Motion Comic Teaser` / `Vạn Tích Tribute`
  under a small gold rule. **5.45–6.0 s** credits fade softly to pure black.
- No DOF/`drawBlurredLayer` on this shot: the brief calls for a crisp print-clean card and
  clean credit typography, so rack-focus blur would only harm legibility.

## Honest visual self-check vs ref #01 / #20

Matches the brief:
- Ref #01 homage: warm parchment paper field with a centred crimson/gold mark and lots of
  clean negative space — ours puts the sun-tortoise emblem beside the bold title as briefed,
  inside a print-card double border.
- Ref #20 homage: clean white sans-serif typography on pitch black, no badge, centred block
  with the same quiet hierarchy (production-style line, then two smaller lines).
- All Vietnamese diacritics render precomposed and correct on both phases (`TƯỞNG GIỚI`,
  `ĐỨA CON TRỞ VỀ`, `Chuyển thể từ tiểu thuyết của Nhất Quang`, `Vạn Tích Tribute`) —
  verified at full size on `frames/mid.png` and the t=5.0 s MP4 frame grab.
- Paint-on, dissolve and fade-to-black phases all verified in the delivered MP4 (grabs at
  1.2 s / 3.9 s / 5.0 s), not just in stills.

Falls short (honest):
- The tortoise is a clean flat emblem rather than the reference's hand-painted logo feel;
  the segmented centre scute column still reads slightly stripe-like at small sizes, and
  the head/eyes are minimal.
- The card's large empty top/bottom margins are intentional (ref #01 paper), but a stricter
  title-card crop would carry more presence at thumbnail size.
- The sheet `start` (0.08 s) and `end` (5.88 s) stills are near-black by design (fade from
  black at 0.0–0.6 s, fade to black by 6.0 s); the readable card/credits live at mid-shot
  and t≈5.0 s respectively.
