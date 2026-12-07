"""Generate tailored /necro briefs for Tưởng Giới v2 (Bình Ngô ink-wash) shots s02-s11 and score."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent

SHOTS = [
    (
        "s02", 6.0, "Màn Chống Muỗi Bà Kể",
        "Layered translucent white-silver ink-wash mosquito net curtains parting in multi-plane parallax; inside the warm-silver mist, the tender ink-wash silhouette of Grandmother sitting beside tiny 5-year-old Linh, while translucent ghost-ink motifs of An Dương Vương's crossbow and drifting white/teal-glint goose feathers float across the upper mist.",
        "Slow parallax fly-through past 3 layered foreground mosquito-net curtains (scale 1.00 -> 1.20).",
        "Pure monochrome silver-mist thủy mặc + single soft teal (#10B090) feather-glint accent only.",
    ),
    (
        "s03", 5.0, "Lớp Văn Bênh Mỵ Châu",
        "Dramatic monochrome ink-wash Hanoi high-school classroom: shoulder-length bob silhouette of teen Linh stands tall and defiant in center-left facing shadowy ink silhouettes of seated laughing classmates and a dark ink chalkboard with faint chalk writing 'Mỵ Châu'; a vivid flowing teal spirit-ribbon (drawFlowingRibbon) whips dramatically behind her in the wind.",
        "Heroic slow push-in toward Linh's defiant silhouette + brush calligraphy card 'Linh' with teal seal (#10B090) in clean negative space (homage to ref #05/#12).",
        "High-key pale silver-mist monochrome + vivid Hero Teal (#10B090) flowing ribbon and teal seal.",
    ),
    (
        "s04", 6.0, "Mâm Lễ Rơi Xuống Hồ",
        "Dynamic two-beat sequence: (0-2.5s) foreground ancestral altar bowl & crimson glowing incense embers shatter in slow-mo dark ink & crimson splatter; (2.5-6.0s) sweeping tilt-pan across a mist-shrouded dark ink lake shore as Linh's silhouette plunges backward into mirror-black water, sending expanding concentric white and teal (#10B090) portal ripples across the frame.",
        "Dynamic tilt-pan from shattering altar foreground to plunging lake ripple wipe.",
        "Crimson (#8B1212) incense/embers shatter -> Teal (#10B090) portal ripples on monochrome ink water.",
    ),
    (
        "s05", 6.0, "Xứ Thanh Giang Tộc Rùa",
        "Monumental ink-wash realm of Xứ Thanh Giang: rising out of swirling pale silver-mist water, the colossal ancient silhouette of the Elder Turtle (Tộc Rùa) towers like a mountain with carved shell plates; tiny silhouette of Linh stands on a stone ledge in the foreground holding up the tortoise shell glowing vivid teal (#10B090) with ancient runes.",
        "Epic slow pull-back reveal (exact homage to ref #06 / S043) starting close on Linh + glowing shell, pulling back to reveal the gigantic Turtle Elder silhouette + calligraphy card 'Xứ Thanh Giang' with teal seal.",
        "High-key silver-mist monochrome + glowing Hero Teal (#10B090) shell runes, mist glow, and teal seal.",
    ),
    (
        "s06", 6.0, "Rơi Vào Mỏ Kim Tiền",
        "Beneath an enormous pale ink full moon, a swirling dark ink portal (Cổng Tam Giới) tears open in the sky; a diagonal torrent of votive paper money & coins sweeps across the frame (homage to ref #11 projectile wipe) as Linh's tiny silhouette with trailing teal ribbon tumbles down toward jagged mountains of votive paper & crimson-lit watchtowers below; a giant black-ink golden-rimmed bird silhouette crosses the moon (homage to ref #16 eagle).",
        "Diagonal sweeping pan following the money torrent down toward the mine.",
        "High-key silver-mist sky + Teal (#10B090) ribbon trailing Linh + tiny Crimson (#8B1212) watchtower torches below.",
    ),
    (
        "s07", 5.0, "Mai Rùa Nghe Tiểu Quy",
        "Exact homage to ref #02 and #03 (ink map shot!): top-down aged sumi-e parchment/tortoise-shell map filled with hand-drawn mountain ridge hatching, ink rivers, jagged red danger veins (#8B1212) pulsing around 'MỎ KIM TIỀN', and a bold animated glowing teal (#10B090) route arrow drawing itself southeast across the map toward 'CÂY ĐA LỚN' with an ornate tree emblem.",
        "Slow cinematic map pan + slight zoom-in as the animated teal ink arrow traces the route.",
        "Monochrome ink-parchment map + Crimson (#8B1212) danger veins + animated Teal (#10B090) route arrow.",
    ),
    (
        "s08", 6.0, "Mở Cũi Trên Xe Tiền",
        "High-energy action sequence (homage to ref #04, #09, #15): (0-2.0s) extreme close-up silhouette insert of Linh's hand turning an iron key in a heavy cage padlock (ref #09 hand/spear homage) with teal ribbon streaking past; (2.0-6.0s) explosive ink-wash battle beside the wooden money cart in misty bamboo forest — bearded prisoner whips sweeping black iron chains into crimson-splashed guards and Vàng Đen bandits under red torch splatter.",
        "Sharp insert push-in -> hard cut to lateral tracking pan with dramatic ink & crimson splatter bursts.",
        "Monochrome ink bamboo & silhouettes + vivid Crimson (#C21E1E) torch/action splatter + Teal (#10B090) ribbon streak.",
    ),
    (
        "s09", 5.0, "Gặp Cuội Dưới Trăng",
        "Quiet poetic breath (exact homage to ref #13 & #14 misty calm): huge luminous pale moon behind rolling layers of silver-white sumi-e mist; on a dark rocky ink ridge in midground, crisp silhouettes of Linh (teal ribbon gently fluttering) and Chú Cuội (holding a glowing teal-core paper lantern, pointing toward distant misty Làng Đa roofs & banyan silhouette).",
        "Slow serene pull-back with drifting multi-plane mist + calligraphy card 'Chú Cuội' with teal seal in clean sky space.",
        "High-key silver-mist monochrome + warm-teal (#10B090) lantern glow, ribbon, and teal seal.",
    ),
    (
        "s10", 5.5, "Cây Đa Lớn Nơi Phong Ấn",
        "Colossal ancient Banyan tree (Cây Đa Lớn) filling the frame with cascading ink aerial roots and gnarled trunk; tiny silhouette of Linh steps through foreground roots and raises the tortoise shell — a blinding teal (#10B090) seal burst erupts from the root-gate; final 0.8s delivers a rapid Bình Ngô finale sting (sharp teal/crimson ink slashes & swirling black leaves/feathers like ref #16) slamming to pitch black.",
        "Fly-through past dark foreground aerial roots -> dramatic surge on seal burst -> sting cut to black.",
        "Monochrome ink banyan + explosive Teal (#10B090) seal burst + final brief Crimson (#8B1212) sting into black.",
    ),
    (
        "s11", 4.5, "Biển Hiệu Tưởng Giới (Title Card)",
        "Exact homage to ref #17 (Bình Ngô title card): pitch-black ink ground (#0A0A0C) with slow drifting grey ink mist and faint crimson/silver embers; centered distressed metallic-serif Vietnamese title: line 1 'TƯỞNG GIỚI' in textured silver-white (#ECEBE6) with a subtle vertical ink/sword drip extending below the 'I', line 2 'ĐỨA CON TRỞ VỀ' in blood-crimson (#9E1414), and clean spaced small-caps 'TIỂU THUYẾT · NHẤT QUANG' below.",
        "Majestic slow scale-in (1.00 -> 1.045) from black fade-in (0-0.6s) to clean hold and gentle ember drift.",
        "Pitch black ground + silver-white (#ECEBE6) line 1 + blood-crimson (#9E1414) line 2. Zero teal.",
    ),
]

TEMPLATE = """# Brief bn-{slug}: build and render Shot {num} of "Tưởng Giới" (Bình Ngô ink-wash)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-binhngo/shots/{slug}/`. Throwaway files go in `_mb/bn-{slug}/`. Today is 2026-12-07 (+07).

Context: 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-binhngo/`) in the exact monochrome *thủy mặc* ink-wash style of *Bình Ngô Đại Chiến | Tiền Truyện* (`teardown/binh-ngo/contact.jpg`). Pilot Shot 1 (`productions/tuong-gioi-binhngo/shots/s01/sheet.jpg`) passed look-check and sets the visual bar. Other lanes are building other shots in parallel.

Out of scope: other shot folders; editing `productions/tuong-gioi-binhngo/shared/ink-engine.js` (import from it; put shot-specific helpers in `shots/{slug}/scene.js`); editing `productions/tuong-gioi/` or `productions/tuong-gioi-haibatrung/`.

Decided:
- Canvas: **1920×824 (ultrawide 2.33:1), 24 fps**, duration **exactly {dur} s**.
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/{slug} --width 1920 --height 824 --fps 24 --duration {dur} --out productions/tuong-gioi-binhngo/shots/{slug}/{slug}.mp4 --stills`

## The Shot — {slug}: {title} ({dur} s)
- **Visual Action:** {action}
- **Camera / Transition:** {camera}
- **Color & Accent Discipline:** {accent}

## Mandatory Visual Rules (lessons from Pilot s01!)
1. **HIGH-KEY PALE SILVER-MIST SKY + PITCH-BLACK SUMI-E SILHOUETTES** (except s11 title card which is pitch black): keep the backdrop misty pale grey-silver (`#B8BCBE`–`#E6E7E4`) with dark ink wash clouds so foreground figures pop as razor-sharp `#0B0C0D` sumi-e silhouettes with thin white rim-lights!
2. **NO cartoon oval faces, NO big white cartoon eyes, NO tube arms!** Render characters as sweeping, heroic angular ink silhouettes (tattered cloaks, windswept bob hair, dramatic profiles, dry-brush rim highlights).
3. **Strict 2-accent palette:** >=93% monochrome greyscale/ink/paper; ONLY Hero Teal (`#10B090`) and/or Danger Crimson (`#8B1212`/`#C21E1E`) as specified above.
4. **Vietnamese text:** Always use NFC precomposed UTF-8 strings (never split combining diacritics with char-by-char spacing!).
5. **Deterministic `window.renderAt(t)`:** No `Math.random()` inside `renderAt(t)`; seed everything at init with `mulberry32`.

## Task
1. Glance at `teardown/binh-ngo/contact.jpg`, `productions/tuong-gioi-binhngo/shots/s01/sheet.jpg`, and `productions/tuong-gioi-binhngo/shared/ink-engine.js`.
2. Build `productions/tuong-gioi-binhngo/shots/{slug}/index.html` and `scene.js` (<= 900 lines).
3. Run `--only-stills` first, **LOOK at `sheet.jpg` with your own eyes**, fix any readability/diacritic/contrast issues (1-2 fast rounds), then render the full `{slug}.mp4` with `--stills`.
4. Write `productions/tuong-gioi-binhngo/shots/{slug}/NOTES.md` with ffprobe output and honest visual self-check.

## Done when
`{slug}.mp4` exists (ffprobe confirms {dur} s, 1920×824, 24 fps, audio stream), `sheet.jpg` exists and was visually checked, `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "bn-{slug} finished: {slug}.mp4 {dur}s, sheet productions/tuong-gioi-binhngo/shots/{slug}/sheet.jpg"
"""

for slug, dur, title, action, camera, accent in SHOTS:
    num = int(slug[1:])
    p = ROOT / f"tg23-brief-bn-{slug}.md"
    p.write_text(
        TEMPLATE.format(slug=slug, num=num, dur=dur, title=title, action=action, camera=camera, accent=accent),
        encoding="utf-8",
    )

# Also write score brief for Bình Ngô
score_brief = """# Brief bn-score: synthesize 60.0 s epic ink-wash trailer score for Tưởng Giới v2 (Bình Ngô)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-binhngo/audio/`. Throwaway files go in `_mb/bn-score/`. Today is 2026-12-07 (+07).

Context: We are assembling a 60.0-second ultrawide *Tưởng Giới* ink-wash trailer (`productions/tuong-gioi-binhngo/pipeline.md`) modeled on *Bình Ngô Đại Chiến | Tiền Truyện* (`teardown/binh-ngo/shots.md`). The reference has a dense, driving, dark epic trailer wall (~−12 to −13 LUFS integrated, minimal silence, rising tension into a rapid finale sting, then a dramatic drop on the final title card).

## Task
1. Write a clean Python script `productions/tuong-gioi-binhngo/audio/make_score.py` (numpy + scipy/wave or pure stdlib + numpy; <= 500 lines) that synthesizes a rich, musical, cinematic **60.0 s, 48 kHz stereo** WAV (`productions/tuong-gioi-binhngo/audio/score.wav`):
   - **Musical palette (D minor / Vietnamese ngũ cung pentatonic D-F-G-A-C):**
     - Deep sub/cello ostinato drone (warm detuned sawtooth/triangle low-pass filtered with slow LFO breath)
     - Driving taiko / war-drum percussion (pitched sub-punch + filtered noise body + resonant rim hits) synced to shot boundaries:
       - `0–5s` (s01): ominous deep drone + slow heartbeat war-drum + crimson energy whoosh at 2.5s
       - `5–11s` (s02): warm ethereal plucked đàn tranh / Karplus-Strong pentatonic motif over soft drone
       - `11–16s` (s03): rising rhythmic pulse + sharp wind whoosh on ribbon whip
       - `16–22s` (s04): porcelain shatter transient + deep underwater sub-drop at 18.5s
       - `22–28s` (s05): majestic low brass-like swell + resonant temple bell over Xứ Thanh Giang reveal
       - `28–34s` (s06): rushing wind/paper-storm whooshes + urgent driving war-drums
       - `34–39s` (s07): taut ticking war-drum & plucked tension motif over the map
       - `39–45s` (s08): peak percussion intensity — metallic chain-clank accents, heavy taiko hits, fast driving ostinato
       - `45–50s` (s09): brief poetic breath — shimmering pentatonic plucks + moonlight pad (still alive, not silent)
       - `50–55.5s` (s10): colossal crescendo riser + rapid sting hits (54.7–55.5s) slamming into a massive sub-boom at 55.5s!
       - `55.5–60.0s` (s11): dark resonant tail + single distant bronze bell fading cleanly to silence at 60.0s.
   - Normalize/master with ffmpeg `loudnorm=I=-13:TP=-1.5:LRA=6` so integrated loudness is ~−13 LUFS, true peak <= −1.5 dBTP, zero clipping!
2. Verify with `ffprobe` (exactly 60.00 s, 48000 Hz stereo) and `ffmpeg -af ebur128` (record I, LRA, Peak in `NOTES.md`).
3. Write `productions/tuong-gioi-binhngo/audio/NOTES.md`.

## Done when
`productions/tuong-gioi-binhngo/audio/score.wav` exists (60.0s, 48kHz stereo, ~−13 LUFS, Peak <= −1.5 dBTP) and `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "bn-score finished: score.wav 60.0s, file productions/tuong-gioi-binhngo/audio/score.wav"
"""
(ROOT / "tg23-brief-bn-score.md").write_text(score_brief, encoding="utf-8")
print("Wrote 10 shot briefs + 1 score brief for Binh Ngo.")
