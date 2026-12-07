"""Generate tailored /necro briefs for Tưởng Giới v3 (Hai Bà Trưng flat-vector motion comic) shots s02-s10 and score."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent

SHOTS = [
    (
        "s02", 6.0, "Đêm Trăng & Lời Bà Kể (Spotlight Cradle)",
        "Exact homage to ref #04 (spotlight cradle on dark indigo): single warm cream/gold conical top-down spotlight illuminating Grandmother cradling 5-year-old Linh in warm crimson/sage blankets against a deep dark navy-black background (#0D131A); soft glowing golden vector motifs of An Dương Vương's crossbow and white goose feathers drift gently inside the beam above them.",
        "Slow tender push-in (scale 1.00 -> 1.12) under the top spotlight cone.",
        "Ref #04: deep dark navy-black surround, warm honey/parchment spotlight cone (#FBF5D9/#F1BB86), crimson & sage textiles, bright cream rim-lights.",
    ),
    (
        "s03", 6.0, "Lớp Văn & Ngưỡng Cửa Ngày Giỗ (Foreground-Framed Two-Shot)",
        "Exact homage to ref #05 & #06 (through-foreground doorway framing): dark blurred foreground wooden doorway beams & classroom window frame (drawBlurredLayer blur=7px); crisp midground of teen Linh (black shoulder-length bob, white top + crimson vest/cardigan accent, blue trousers) standing firm in a sunlit Hanoi doorway looking up toward the warm wooden ancestral altar and red incense glow while classmates/family silhouettes frame the edges.",
        "Slow lateral parallax pan across the 2.5D foreground doorway beams.",
        "Ref #05-#06: dark olive-wood foreground silhouette, pale cyan afternoon sky outside, warm parchment/crimson/gold interior accents, crisp white rim-lights.",
    ),
    (
        "s04", 6.0, "Biến Cố Mâm Lễ — Khoảng Lặng (Black Break + Grief Wide)",
        "Exact homage to ref #07 (93.6-99s act-break black + high-angle diagonal hall wide!): (0.0-1.2s) pitch-black silence act-break fading gently in; (1.2-6.0s) high-angle diagonal wide of a dramatic crimson hall/carpet floor (#4F1D15 / #841A1C) with shattered porcelain offering shards at lower-left where tiny teen Linh kneels with eyes shut, hand pressed to her chest; at upper-right, a blown-out hazy parchment doorway (#FBF5D9) where a sage-green Thanh Giang spirit attendant stands waiting in golden mist.",
        "1.2s fade from black -> high-angle diagonal wide with slow somber push-in (scale 1.00 -> 1.08).",
        "Ref #07: deep crimson diagonal floor, blown-out warm parchment doorway glare upper-right, sage-green attendant silhouette, crisp olive contours.",
    ),
    (
        "s05", 4.5, "Trao Mai Rùa & Giọt Nước Mắt (Double ECU)",
        "Exact homage to ref #08 -> #09 (two crisp 2.25s hard-cut ECUs!): (0.0-2.25s) ECU of sage-green sleeves (#446A48/#6A9C67) presenting the ancient carved gold-bronze Tortoise Shell (with Đông Sơn spiral meander band & glowing runes) horizontally over the deep crimson floor; (2.25-4.5s) hard cut to tight ECU of Linh's honey-lit face (#F1BB86/#E19463), eyes gently shut, dark bob hair with bright cream rim-light, one hand lifting a finger to wipe a single glistening white tear.",
        "Two crisp static/micro-pan ECUs joined by a clean hard cut at t=2.25s.",
        "Ref #08-#09: sage-green + gold-bronze over crimson -> warm honey skin tones, bright cream rim light, soft blurred warm parchment background.",
    ),
    (
        "s06", 7.5, "TIÊU ĐIỂM t=106s: Bàn Tay Nắm Mai Rùa (Rack-Focus Pivot)",
        "EXACT HOMAGE to the user's linked t=106s focal moment (ref #10 & #11, shot_010.jpg -> shot_011.jpg)! Left half of frame is a HUGE soft-focus blurred foreground (drawBlurredLayer, blur 14px -> smoothly racking to 6px) showing Linh's crimson sleeve (#841A1C) and hand firmly gripping the ancient gold-bronze Tortoise Shell with a diagonal golden light-beam/relic edge cutting toward lower-right; background right half is RAZOR-SHARP (blur 0px -> gently softening to 4px as focus shifts) in blown-out hazy parchment doorway light (#FBF5D9) where the sage-green Thanh Giang Turtle Attendant steps into frame and bows deeply with hands clasped in oath!",
        "Signature shallow-DOF rack-focus pull + slow rightward camera pan revealing the bowing sage-green attendant in hazy doorway light.",
        "Ref #10-#11 (t=106s): bold crimson-vs-sage split across frame, blown parchment doorway haze, crisp cream rim-light, deliberate Gaussian foreground blur.",
    ),
    (
        "s07", 6.0, "Tù Và Cổ & Rơi Vào Mỏ Kim Tiền (Horns ECU -> Falling Wide)",
        "Exact homage to ref #12 (soft-focus horns ECU) -> ref #18 (high wide falling through cream sky): (0.0-2.2s) soft-focus ECU of hands lifting two curved sage-green/bronze ancient war horns against a pale cream sky (#FBF5D9); (2.2-6.0s) hard cut to dramatic high wide shot of a warm cream sky void where teen Linh (crimson/white) tumbles diagonally amid a storm of swirling golden votive paper money & crimson-fletched arrows, dark olive cliff edge on the left.",
        "Soft-focus ECU -> hard cut at t=2.2s -> high wide slow diagonal drift.",
        "Ref #12 & #18: pale cream sky (#FBF5D9), deep sage-green horns, crimson/gold/olive falling silhouettes.",
    ),
    (
        "s08", 6.0, "Giải Cứu Trên Xe Tiền (Heroic Low-Angle Rally Wide)",
        "Exact homage to ref #13 & #16 (low-angle heroic wide through blurred foreground crowd): bottom third is a dark blurred foreground crowd of guards & Vàng Đen bandits raising spears/swords (drawBlurredLayer blur=7px); crisp midground shows the elevated wooden money cart where Linh unlocks the iron cage and the bearded prisoner bursts free raising his broken chains against warm ochre-pink battle haze and thatched mine watchtowers.",
        "Low-angle heroic slow push-in past the blurred foreground weapon silhouettes.",
        "Ref #13 & #16: warm ochre-gold & soft pink battle haze, dark olive-brown crowd silhouettes, crimson & sage accents, crisp white rim-lights.",
    ),
    (
        "s09", 6.0, "Cuội & Cây Đa Lớn (Cyan Sky Heroic Tableau)",
        "Exact homage to ref #14 (profile CU against cyan sky) -> ref #19 (memorial pale-cyan sun sky tableau!): (0.0-2.2s) crisp profile close-up of Linh looking fiercely upward against a pale cyan sky (#CAEBE4), arm raised holding the glowing gold Tortoise Shell, bold cream rim-light; (2.2-6.0s) hard cut to wide low-angle heroic tableau beneath a luminous white sun in pale cyan sky (#CAEBE4) — Linh (crimson/white) and Chú Cuội (sage-green) stand resolute before the monumental Banyan tree (Cây Đa Lớn) as golden light radiates from the root seal.",
        "Sharp profile CU -> hard cut at t=2.2s -> held heroic low-angle wide tableau with gentle light rays.",
        "Ref #14 & #19: iconic pale cyan release sky (#CAEBE4), bright white sun disc, crimson + sage + gold-bronze contrast.",
    ),
    (
        "s10", 6.0, "Tưởng Giới — Bảng Tên & Credit",
        "Exact homage to ref #01 & #20: (0.0-0.6s) fade from black onto a crisp warm parchment card (#FBF5D9) with a hand-drawn crimson-gold Đông Sơn sun-tortoise emblem painting on cleanly beside bold Vietnamese title 'TƯỞNG GIỚI' / 'ĐỨA CON TRỞ VỀ'; (3.4-6.0s) gentle dissolve to pitch-black end credit block in clean white sans-serif ('Chuyển thể từ tiểu thuyết của Nhất Quang · Motion Comic Teaser · Vạn Tích Tribute') fading softly to black.",
        "Clean static card -> gentle dissolve to black credit block -> fade out.",
        "Ref #01 & #20: warm parchment (#FBF5D9) + crimson/gold mark -> clean white sans-serif on pitch black.",
    ),
]

TEMPLATE = """# Brief hbt-{slug}: build and render Shot {num} of "Tưởng Giới" (Hai Bà Trưng motion comic)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-haibatrung/shots/{slug}/`. Throwaway files go in `_mb/hbt-{slug}/`. Today is 2026-12-07 (+07).

Context: 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-haibatrung/`) in the exact flat-vector motion-comic style of Vạn Tích / Vinamation's *Hai Bà Trưng* (`teardown/hai-ba-trung/contact.jpg`). Pilot Shot 1 (`productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`) passed look-check and sets the visual bar. Other lanes are building other shots in parallel.

Out of scope: other shot folders; editing `productions/tuong-gioi-haibatrung/shared/comic-engine.js` (import from it; put shot-specific helpers in `shots/{slug}/scene.js`); editing `productions/tuong-gioi/` or `productions/tuong-gioi-binhngo/`.

Decided:
- Canvas: **1920×1080 (16:9), 24 fps**, duration **exactly {dur} s**.
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/{slug} --width 1920 --height 1080 --fps 24 --duration {dur} --out productions/tuong-gioi-haibatrung/shots/{slug}/{slug}.mp4 --stills`

## The Shot — {slug}: {title} ({dur} s)
- **Visual Action:** {action}
- **Camera / Transition:** {camera}
- **Palette & Reference Homage:** {palette}

## Mandatory Visual Rules (from `teardown/hai-ba-trung/contact.jpg` & Pilot s01!)
1. **Clean flat-vector motion comic:** 2–3 flat cel tones per form, olive-brown contours (`#484A31`), bright cream rim-lights (`#FFF9EA`), smooth sky/haze gradients — grain-free drama frames!
2. **Sleek character proportions:** Natural short necks, clean 3/4 or profile jawlines, confident almond eyes, expressive brows, crisp hair locks — NO stiff cylindrical necks or staring symmetrical oval faces!
3. **Depth of field (`drawBlurredLayer`):** Use smooth Gaussian blur on foreground silhouettes / rack-focus planes where specified!
4. **Vietnamese text:** Always use NFC precomposed UTF-8 strings (never split combining diacritics with char-by-char spacing!).
5. **Corner badge:** Call `drawCornerBadge(ctx, W, H)` on every drama frame (omit on pitch-black credits).
6. **Deterministic `window.renderAt(t)`:** No `Math.random()` inside `renderAt(t)`.

## Task
1. Look at `teardown/hai-ba-trung/contact.jpg` (especially the referenced frame numbers!), `productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`, and `productions/tuong-gioi-haibatrung/shared/comic-engine.js`.
2. Build `productions/tuong-gioi-haibatrung/shots/{slug}/index.html` and `scene.js` (<= 900 lines).
3. Run `--only-stills` first, **LOOK at `sheet.jpg` with your own eyes**, refine any composition/diacritic/DOF issues (1–2 fast rounds), then render the full `{slug}.mp4` with `--stills`.
4. Write `productions/tuong-gioi-haibatrung/shots/{slug}/NOTES.md` with ffprobe output and honest visual self-check.

## Done when
`{slug}.mp4` exists (ffprobe confirms {dur} s, 1920×1080, 24 fps, audio stream), `sheet.jpg` exists and was visually checked, `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "hbt-{slug} finished: {slug}.mp4 {dur}s, sheet productions/tuong-gioi-haibatrung/shots/{slug}/sheet.jpg"
"""

for slug, dur, title, action, camera, palette in SHOTS:
    num = int(slug[1:])
    p = ROOT / f"tg23-brief-hbt-{slug}.md"
    p.write_text(
        TEMPLATE.format(slug=slug, num=num, dur=dur, title=title, action=action, camera=camera, palette=palette),
        encoding="utf-8",
    )

score_brief = """# Brief hbt-score: synthesize 60.0 s dynamic orchestral motion-comic score for Tưởng Giới v3 (Hai Bà Trưng)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-haibatrung/audio/`. Throwaway files go in `_mb/hbt-score/`. Today is 2026-12-07 (+07).

Context: We are assembling a 60.0-second 16:9 *Tưởng Giới* flat-vector motion comic (`productions/tuong-gioi-haibatrung/pipeline.md`) modeled on Vạn Tích's *Hai Bà Trưng* (`teardown/hai-ba-trung/shots.md`). The reference's sonic signature is **dramatic dynamics**: integrated **−14.3 LUFS** (LRA ~11–13 LU), warm Western epic-orchestral strings/brass/drums, a **1.2 s near-silence + black act-break dip**, a **−9 dB quiet emotional trough** during the grief & `t=106s` rack-focus oath pivot, then resonant **war-horn blasts** exploding into a triumphant heroic rally climax!

## Task
1. Write a clean Python script `productions/tuong-gioi-haibatrung/audio/make_score.py` (numpy + wave; <= 500 lines) that synthesizes a rich, musical **60.0 s, 48 kHz stereo** WAV (`productions/tuong-gioi-haibatrung/audio/score.wav`):
   - **Timeline synced to `productions/tuong-gioi-haibatrung/pipeline.md` (10 shots = 60.0 s):**
     - `0.0–6.0s` (s01 Poster -> Map): noble orchestral string swell + warm brass fifths (E minor / G major heroic).
     - `6.0–12.0s` (s02 Spotlight Cradle): tender solo cello/harp-like arpeggio in warm major/minor.
     - `12.0–18.0s` (s03 Doorway tension): pulsing low strings building dramatic tension.
     - `18.0–19.2s` (s04 Black Act-Break): **near-silence dip** (exact ref 93.6–96.5s signature!).
     - `19.2–28.5s` (s04 Grief Wide + s05 Double ECU): **−9 dB quiet emotional trough** — fragile sustained high string + sparse single piano/bell notes (mirrors ref 100–110s −25.2 dB dip!).
     - `28.5–36.0s` (s06 **t=106s Rack-Focus Pivot**): starts whisper-quiet on the blurred hand grip, then a slow, spine-tingling low cello + timpani roll crescendo rises as the attendant bows in oath!
     - `36.0–42.0s` (s07 War Horns ECU -> Falling): **bold deep bronze war-horn blast** at 36.2s & 37.4s -> urgent orchestral brass + pounding epic drums at 38.2s!
     - `42.0–48.0s` (s08 Heroic Rally Wide): full-throttle epic orchestral climax (driving timpani/toms, soaring brass melody, thick string chords).
     - `48.0–54.0s` (s09 Cyan Sky Tableau): triumphant, bright, open heroic major chord resolution with shimmering high strings.
     - `54.0–60.0s` (s10 Title & Credits): graceful decrescendo tail into a warm decaying chord fading cleanly to silence at 60.0s.
   - Normalize/master with ffmpeg `loudnorm=I=-14.3:TP=-1.5:LRA=11` so integrated loudness is ~−14.3 LUFS, true peak <= −1.5 dBTP, preserving the wide dynamic range!
2. Verify with `ffprobe` (exactly 60.00 s, 48000 Hz stereo) and `ffmpeg -af ebur128` (record I, LRA, Peak in `NOTES.md`).
3. Write `productions/tuong-gioi-haibatrung/audio/NOTES.md`.

## Done when
`productions/tuong-gioi-haibatrung/audio/score.wav` exists (60.0s, 48kHz stereo, ~−14.3 LUFS, Peak <= −1.5 dBTP) and `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "hbt-score finished: score.wav 60.0s, file productions/tuong-gioi-haibatrung/audio/score.wav"
"""
(ROOT / "tg23-brief-hbt-score.md").write_text(score_brief, encoding="utf-8")
print("Wrote 9 shot briefs + 1 score brief for Hai Ba Trung.")
