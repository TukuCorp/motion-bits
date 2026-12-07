# Pipeline: Tưởng Giới v2 — Bình Ngô Đại Chiến Ink-Wash Style (`tuong-gioi-binhngo`)

Reverse-engineered from Đuốc Mồi / Việt Sử Kiêu Hùng's *Bình Ngô Đại Chiến | Tiền Truyện* (`teardown/binh-ngo/shots.md`, `teardown/binh-ngo/contact.jpg`).

## Visual DNA to match (from `teardown/binh-ngo/contact.jpg`)
- **Format:** Ultrawide **2.33:1 (`1920×824` @ 24 fps)**, full-bleed, no letterbox bars.
- **Medium:** Monochrome **digital ink-wash (thủy mặc)** — smoky greyscale washes, dry-brush bristle edges, splatter, visible paper grain, dramatic silhouette contrast.
- **Strict 2-accent color discipline (~95%+ monochrome, <=5% saturated accent):**
  - **Hero Teal (`#10B090`, `#0D7A66`, `#38D9B5`)**: Linh's spirit aura / teal ribbon-scarf, Tộc Rùa / mai rùa glowing runes, Cuội's lantern/moonlight accent, hero calligraphy seals.
  - **Danger Crimson (`#8B1212`, `#B51A1A`, `#5C0A0A`)**: Đạo sĩ's interrogation energy, broken altar incense/blood-red embers, Mỏ Kim Tiền guards/bandits & warning veins on maps, villain seals, and line 2 of the title card.
- **Camera & Transitions:** Slow Ken Burns push-ins on portraits, pull-back reveals (framing foreground silhouettes), multi-plane parallax mist pans, ink-bleed morph dissolves, projectile/money-stream wipes, and rapid sting flashes into the title card.
- **Typography:** Vertical/stacked expressive Vietnamese brush calligraphy + tiny colored seal stamp on key hero/place cards (e.g. "Sử Tướng", "Linh", "Xứ Thanh Giang", "Chú Cuội"); final title card on stark black ground with distressed metallic serif caps (`TƯỞNG GIỚI` silver + `ĐỨA CON TRỞ VỀ` blood-red, subtitle `TIỂU THUYẾT NHẤT QUANG`).
- **Audio:** Epic dark trailer bed (taiko/war drums, low cello/sub drone, wind/ink whooshes, plucked đàn tranh/tỳ bà motifs, impact stings) mixed to **−13 LUFS** (matching the source's loud trailer density, true peak ≤ −1.5 dBTP). No VO narration (stays a visual teaser like v1).

## Tech Stack (free/local)
- **Renderer:** HTML5 Canvas2D + shared `productions/tuong-gioi-binhngo/shared/ink-engine.js` rendered deterministically at `1920×824 @ 24 fps` via `scripts/render_html_shot.py` (Playwright Chromium + ffmpeg).
- **Audio:** Python procedural synthesis (`productions/tuong-gioi-binhngo/audio/make_score.py` → `score.wav`, 60.0 s, 48 kHz stereo).
- **Assembly:** `scripts/assemble_binhngo.py` → `productions/tuong-gioi-binhngo/tuong-gioi-binhngo.mp4` + share copy.

## Beat Sheet (11 shots, 60.0 s total — same verified *Tưởng Giới* story beats from `productions/tuong-gioi/research.md`)

| Shot | Dur | Title (VI / EN) | Visual Action & Bình Ngô Adaptation | Camera / Transition | Accent & Type Card |
|---|---|---|---|---|---|
| s01 | 5.0 s | Đêm Trăng Truy Vấn Sử Tướng | Moonlit ancient citadel battlements in smoky ink mist; crimson-eyed đạo sĩ looms over kneeling young Sử Tướng clutching his head as purple-crimson ink veins crack the air; spear-soldier silhouettes ring the foreground. | Slow dramatic push-in from wide mist to intense duel; ink-bleed in. | Crimson `#8B1212` veins + brush card **"Sử Tướng"** + red seal. |
| s02 | 6.0 s | Màn Chống Muỗi Bà Kể | Layered translucent white-grey wash curtains (mosquito net) part in parallax; warm-silver ink wash silhouette of grandmother telling Mỵ Châu–Trọng Thủy (goose-feather ink motifs & ghostly crossbow silhouette drifting in mist above 5yo Linh). | Slow parallax fly-through past foreground net layers. | Pure monochrome + single soft teal `#10B090` feather-glow glint. |
| s03 | 5.0 s | Lớp Văn Bênh Mỵ Châu | Dramatic monochrome ink-wash classroom: short-bob teen Linh stands defiantly in crisp silhouette facing rows of shadowy laughing classmates and chalkboard; a flowing teal spirit-ribbon whips behind her as she defends Mỵ Châu. | Push-in to hero portrait close-up (#05/#12 style). | Teal `#10B090` ribbon + brush card **"Linh"** + teal seal. |
| s04 | 6.0 s | Mâm Lễ Rơi Xuống Hồ | Extreme foreground porcelain bowl & red incense embers shatter in slow-mo ink splatter; camera pulls/pans across the dark ink shore as Linh falls backward into a vast mirror-black lake, concentric white/teal ink ripples swallowing the frame. | Dynamic tilt-pan + ink-splash wipe into water. | Crimson `#8B1212` incense/embers -> Teal `#10B090` water portal ripple. |
| s05 | 6.0 s | Xứ Thanh Giang Tộc Rùa | Monumental ink-wash underwater/misty hall: towering ancient silhouette of the colossal Turtle Elder (Tộc Rùa) rises out of smoky wash; tiny Linh stands before the stone altar as the carved tortoise shell glows vivid teal. | Slow epic pull-back reveal (like ref #06/S043) showing massive scale. | Teal `#10B090` shell runes & mist glow + card **"Xứ Thanh Giang"** + teal seal. |
| s06 | 6.0 s | Rơi Vào Mỏ Kim Tiền | Cổng Tam Giới tears open beneath an enormous pale ink moon; a torrent of votive paper money & coins sweeps diagonally across the frame like ref #11's projectile wipe as Linh tumbles down into jagged mountains of offerings; golden-ink winged creature silhouette crosses the moon (like ref #16 eagle). | Diagonal sweeping pan + projectile wipe motion. | Monochrome + glint of crimson torches below & teal ribbon trailing Linh. |
| s07 | 5.0 s | Mai Rùa Nghe Tiểu Quy | Ink-map shot (exact ref #02/#03 homage!): top-down weathered tortoise-shell map with mountain ink-hatching, red danger veins at "Mỏ Kim Tiền", and an animated glowing teal route arrow tracing southeast toward "Cây Đa Lớn". | Slow map pan/zoom with animated ink route draw-on. | Crimson `#8B1212` danger veins + animated Teal `#10B090` route arrow. |
| s08 | 6.0 s | Mở Cũi Trên Xe Tiền | High-energy action flurry (ref #04/#07/#15 style): ink-wash money cart under red torchlight; Linh's hand unlocks the iron cage (extreme detail insert like ref #09!) as the bearded prisoner whips iron chains into crimson-splashed guards & Vàng Đen bandits in misty bamboo forest. | Fast whip-cuts / push-in on lock -> explosive chain-arc action. | Crimson `#B51A1A` blood/torch splashes + Teal `#10B090` ribbon streak. |
| s09 | 5.0 s | Gặp Cuội Dưới Trăng | Quiet poetic breath (ref #13/#14 mist calm): vast full moon behind dark ink silhouettes of Linh and Chú Cuội sitting on a rocky ridge in layered silver mist; Cuội points toward distant Làng Đa silhouettes. | Slow serene pull-back with drifting mist layers. | Teal `#10B090` lantern/moonlight rim + card **"Chú Cuội"** + teal seal. |
| s10 | 5.5 s | Cây Đa Lớn Nơi Phong Ấn | Colossal ancient Banyan tree (Cây Đa Lớn) with cascading ink aerial roots; tiny Linh raises the glowing teal tortoise shell before the sealed root-gate; rapid finale energy sting (brief teal/crimson ink flashes & swirling leaves/feathers like ref #16) into black. | Fly-through past foreground roots -> dramatic surge + sting to black. | Intense Teal `#10B090` seal burst + final crimson/black flash sting. |
| s11 | 4.5 s | Biển Hiệu Tưởng Giới (Title Card) | Exact ref #17 homage: stark `#0A0A0C` ink-black ground with drifting embers/mist; distressed metallic-serif Vietnamese title **`TƯỞNG GIỚI`** (silver-white `#E8E8EA`, subtle ink drip on `I`) above **`ĐỨA CON TRỞ VỀ`** (blood-crimson `#9E1414`), small caps **`TIỂU THUYẾT · NHẤT QUANG`** below. | Subtle majestic slow scale-in (1.00 -> 1.04) + ink ember drift. | Silver `#E8E8EA` + Crimson `#9E1414` on pitch black. |

Total: `5 + 6 + 5 + 6 + 6 + 6 + 5 + 6 + 5 + 5.5 + 4.5 = 60.0 s`.

## Gates
1. Pilot `bn-s01` passes agy visual look-check against `teardown/binh-ngo/contact.jpg` before launching `s02–s11`.
2. Remaining 10 shots (`bn-s02`..`bn-s11`) built in parallel waves on `opencode/tinsel-alpha-free`, look-checked by agy.
3. Procedural epic trailer score (`score.wav`) + assembly (`tuong-gioi-binhngo.mp4`) verified with ffprobe, loudness, and 11-shot contact sheet.
