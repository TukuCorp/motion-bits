# Pipeline: Tưởng Giới v3 — Hai Bà Trưng Flat-Vector Motion Comic Style (`tuong-gioi-haibatrung`)

Reverse-engineered from Vạn Tích / Vinamation's *Hai Bà Trưng* motion comic (`teardown/hai-ba-trung/shots.md`, `teardown/hai-ba-trung/contact.jpg`, focal moment `t=106s` / `shot_010.jpg`).

## Visual DNA to match (from `teardown/hai-ba-trung/contact.jpg`)
- **Format:** Standard **16:9 (`1920×1080` @ 24 fps)**, full-frame (with optional graphic framing like foreground stalactites/doorways).
- **Medium:** **Clean flat-vector motion comic** (Vạn Tích / Vinamation style) — crisp geometric vector shapes, 2–3 flat cel tones per form, dark olive-brown contours (`#484A31`), and **bright cream/white rim-light edges** separating hair, shoulders, and hands from soft-gradient skies and hazy doorways. Grain-free drama frames; texture/pattern reserved for the opening paper card and the patterned infographic map.
- **Signature Palette (exact sampled hex from `teardown/hai-ba-trung/shots.md`):**
  - Warm parchment light & doorway glare: `#FBF5D9`
  - Honey skin light / warm wood: `#F1BB86`, `#E19463`
  - Hero crimson (Linh's scarf/cardigan/altar carpet): `#841A1C`, deep `#4F1D15`
  - Attendant / forest / Tộc Rùa sage-emerald green: `#446A48`, `#6A9C67`
  - Dark olive contour & shadow mass: `#484A31`, `#26291D`
  - Gold-bronze armor, tortoise-shell runes, Đông Sơn spiral meander: `#B97B47`, `#E6B85C`
  - Pale cyan release sky: `#CAEBE4`
  - Infographic map navy sea: `#0E1A2B`
- **Signature Camera & Transitions:**
  - **Shallow Depth-of-Field Rack Focus (`filter: blur()`)**: blurred foreground silhouettes (crowds, roots, stalactites, or the huge foreground gripping hand at `t=106s`!) paired with a razor-sharp midground/background witness!
  - **Pattern-wipe transition** (herringbone/wave/dot patterns crawling into a stylized folk map of Xứ Thanh Giang & Mỏ Kim Tiền, exact homage to ref #03!).
  - **Act-break black + silence pivot** into the **ref `t=106s` sequence**: high-angle wide grief -> heirloom ECU -> tear/resolve face ECU -> **rack-focus blurred foreground hand gripping the tortoise shell while the Elder Turtle/attendant bows sharp in hazy doorway light** -> heroic low-angle wide -> pale cyan sky tableau!
- **Audio:** Cinematic orchestral-epic bed (strings, brass swells, war drums, war-horn blasts) with **dramatic dynamics**: integrated **−14.3 LUFS** (LRA ~11–13 LU), a ~1.5 s near-silence + black act-break dip and a −9 dB quiet passage during the grief/rack-focus pivot before swelling into the rally/climax!

## Tech Stack (free/local)
- **Renderer:** HTML5 Canvas2D / Inline SVG + CSS `filter: blur()` layers + shared `productions/tuong-gioi-haibatrung/shared/comic-engine.js`, rendered deterministically at `1920×1080 @ 24 fps` via `scripts/render_html_shot.py`.
- **Audio:** Python procedural synthesis (`productions/tuong-gioi-haibatrung/audio/make_score.py` → `score.wav`, 60.0 s, 48 kHz stereo, −14.3 LUFS with the signature quiet pivot dip).
- **Assembly:** `scripts/assemble_haibatrung.py` → `productions/tuong-gioi-haibatrung/tuong-gioi-haibatrung.mp4` + share copy.

## Beat Sheet (10 shots, 60.0 s total — same verified *Tưởng Giới* story beats mapped to Hai Bà Trưng's motion-comic grammar)

| Shot | Dur | Title (VI / EN) | Visual Action & Vạn Tích Motion-Comic Adaptation | Camera / Transition | Ref Homage |
|---|---|---|---|---|---|
| s01 | 6.0 s | Khai Màn & Bản Đồ Tưởng Giới | Painterly gold/crimson hero poster of Linh & Thần Kim Quy in flat-vector Đông Sơn meander armor -> **pattern-wipe** (herringbone/wave/dot tiles crawl across) into the infographic map of *Xứ Thanh Giang — Mỏ Kim Tiền — Làng Đa* in yellow dot-field, crimson herringbone, navy wave sea, serif map labels. | Slow push -> geometric pattern-wipe -> static map reveal. | Ref #01–#03 |
| s02 | 6.0 s | Đêm Trăng & Lời Bà Kể | Single warm top-down spotlight cone on dark indigo ground (ref #04): Grandmother cradles young Linh in her arms, telling the legend of An Dương Vương & Mỵ Châu (golden crossbow & white goose-feather silhouettes glowing in the light cone). | Slow intimate push-in under spotlight cone. | Ref #04 |
| s03 | 6.0 s | Lớp Văn & Cơn Giận Ngày Giỗ | Through-foreground doorway/classroom framing (ref #05/#06): teen Linh (black bob, white top + crimson cardigan accent, blue trousers) stands firm in classroom & home doorway, sharp midground against warm afternoon doorway glow; red/gold altar vessels behind. | Slow lateral pan across 2.5D foreground frame. | Ref #05–#06 |
| s04 | 6.0 s | Biến Cố Mâm Lễ — Khoảng Lặng (Black Break + Grief Wide) | 1.2 s fade-to-black + silence act break -> **High-angle diagonal wide** (exact ref #07!): crimson floor/carpet diagonal, broken porcelain shards at lower-left where Linh kneels with eyes shut, hand to chest; glowing hazy doorway/lake-mist glare at upper-right where a green-robed Thanh Giang spirit figure awaits. | High-angle wide, slow somber push-in. | Ref #07 (93.6–99s) |
| s05 | 4.5 s | Trao Mai Rùa & Giọt Nước Mắt (Double ECU) | Two crisp 2.25 s hard-cut ECUs (exact ref #08 -> #09!): (a) sage-green sleeves presenting the carved gold-bronze Tortoise Shell horizontally over crimson ground; (b) ECU of Linh's warm honey-lit face, eyes closed, one finger wiping a single tear with crisp white rim light. | Hard cut between two static/micro-pan ECUs. | Ref #08–#09 |
| s06 | 7.5 s | **TIÊU ĐIỂM `t=106s`: Bàn Tay Nắm Mai Rùa (Rack-Focus Pivot)** | **Exact homage to the user's linked `t=106s` (`shot_010`–`shot_011`)!** Huge **soft-focus blurred** foreground crimson sleeve & hand gripping the ancient bronze Tortoise Shell + glowing diagonal beam; razor-sharp background in hazy parchment doorway light where the green-clad Thanh Giang Turtle Attendant bows deeply, hands clasped! Smooth rack-focus shift & slow pan right. | Shallow-DOF rack focus (CSS/Canvas blur swap) + slow pan right. | **Ref #10–#11 (`t=106s`)** |
| s07 | 6.0 s | Rơi Vào Mỏ Kim Tiền & Khúc Tù Và | Soft-focus ECU of bronze Đông Sơn drum/horn raised against pale cream sky (ref #12) -> high wide falling shot (ref #18!): Linh tumbling amid a diagonal storm of golden votive paper money & red-crimson bandit arrows across a warm cream sky. | ECU -> hard cut -> high wide slow diagonal drift. | Ref #12 & #18 |
| s08 | 6.0 s | Giải Cứu Trên Xe Tiền | Low-angle heroic wide (ref #13 & #16): silhouetted guards and Vàng Đen bandits with raised spears/weapons soft-blurred in foreground; crisp midground Linh unlocking the wooden cage as the bearded prisoner breaks his chains against a warm ochre-pink battle haze. | Low-angle heroic push-in through blurred foreground crowd. | Ref #13 & #16 |
| s09 | 6.0 s | Cuội & Cây Đa Lớn (Cyan Sky Tableau) | Heroic low-angle **pale cyan sky (`#CAEBE4`) & white sun** memorial tableau (exact ref #14 & #19!): Linh (crimson/white) and Chú Cuội (sage-green) stand resolute before the towering Great Banyan silhouette, tortoise shell raised high as golden meander light radiates outward; sharp profile CU beat of Linh's determined gaze. | Low heroic static -> crisp profile CU -> wide sky tableau. | Ref #14 & #19 |
| s10 | 6.0 s | Tưởng Giới — Bảng Tên & Credit | Fade to black -> clean Vạn Tích-style warm parchment/gold emblem & crisp Vietnamese title card **`TƯỞNG GIỚI`** / **`ĐỨA CON TRỞ VỀ`** (`Chuyển thể từ tiểu thuyết của Nhất Quang`), clean credit block fading softly to black. | Gentle fade-in, clean slow scroll/hold, fade out. | Ref #01 & #20 |

Total: `6 + 6 + 6 + 6 + 4.5 + 7.5 + 6 + 6 + 6 + 6 = 60.0 s`.

## Gates
1. Pilot `hbt-s01` passes agy visual look-check against `teardown/hai-ba-trung/contact.jpg` (#02–#03) before launching `s02–s10`.
2. Remaining 9 shots (`hbt-s02`..`hbt-s10`) built in parallel waves on `opencode/tinsel-alpha-free`, look-checked by agy (with extra care on the `t=106s` rack-focus showcase `s06`!).
3. Procedural dynamic orchestral score (`score.wav`, −14.3 LUFS with the silence & −9 dB pivot dip) + assembly (`tuong-gioi-haibatrung.mp4`) verified with ffprobe, loudness, and 10-shot contact sheet.
