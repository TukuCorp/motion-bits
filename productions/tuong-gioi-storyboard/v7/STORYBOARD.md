# Tưởng Giới ink teaser v7: storyboard and cadence spec

Source data: `productions/tuong-gioi-storyboard/v7/beats-v7.json` (60.0 s full teaser, 9 beats across 3 acts; 22.0 s 3-beat pilot flagged).

## 1. Local cadence pass on Bình Ngô reference (0 credits)

Measured locally on 2026-12-10 from `source/binh-ngo/ref_showcase.mp4` (`ffprobe`: 95.143 s, 854x366, 23.976 fps; `ffmpeg select='gt(scene,0.28)'` saved to `v7/cadence/cuts_raw.txt`; 48-tile sheet viewed at `v7/cadence/ref_showcase_sheet.png`) and cross-checked with `teardown/binh-ngo/shots.md:28,126-149`.

- **Cut list in `ref_showcase.mp4` (20 cuts):** `10.97, 11.85, 11.89, 13.47, 27.49, 32.37, 38.66, 40.71, 41.67, 43.84, 44.25, 46.34, 48.30, 49.34, 51.59, 72.20, 78.20, 84.21, 92.51, 93.59 s`.
- **Two distinct shot durations (never a flat 4 s metronome):**
  - Atmospheric, character-reveal, and emotional shots hold **6.0 to 14.0 s** (`10.97 s` map, `14.01 s` Đinh Lễ intro, `6.30 s` cavalry wide, `20.60 s` Nguyễn Xí sequence, `6.01 s` forest ride, `6.01 s` dog pack alert, `8.30 s` hound leap).
  - Combat bursts cut every **0.4 to 2.2 s** (`0.88, 1.63, 2.04, 0.96, 2.17, 0.42, 2.08, 1.96, 1.04, 2.25 s`).
- **Framing and visual clarity observed on `v7/cadence/ref_showcase_sheet.png`:**
  - Faces and eyes appear in tight portraits or clear medium shots (row 2 cols 2-4, row 6 cols 4-6, row 8 col 6), never as 18 px distant figures.
  - Backgrounds stay clean silver-grey washes (`#B0B0B0` to `#F0F0F0`) behind dark ink silhouettes (`#101010` to `#303030`) with ~2.5% saturated pixels (`#10B090` teal for heroes, `#701010` red for threats; `teardown/binh-ngo/shots.md:79-85`).

### How v7 applies this cadence

1. Replace v4-v6's uniform 14 x 4 s montage with **9 beats** whose lengths match their function: **6-10 s** for emotional/character/reveal beats (`v7_02, v7_03, v7_05, v7_08, v7_09`) and **4-6 s** for hook and kinetic action (`v7_01, v7_04, v7_06, v7_07`).
2. Drop Flow-blocked `b03` (classroom, deleted on every attempt in `v5-v6flow.md:19` and `plans/2026-12-09-tg-ink-v5-motion-plan.html:406`).
3. Thread one concrete visual token across all three acts (`anidoodle/SKILL.md:54`; `productions/tuong-gioi/research.md:60,85`): **Bà's jade beads** (`v7_03`) transforming into **Kim Quy's glowing carved turtle shell** (`v7_05` to `v7_09`).
4. Keep transitions to **hard cuts and 0.3-0.4 s fades to black** only (`00-brief.md:22`, DEC-012). No displacement warps or watery ink-bleed morphs.

## 2. Full 60.0 s Beat Sheet (9 Beats, 3 Acts)

| Beat | Legacy | Time | Dur | Act | Pilot | Shot Size | Flow Model | Transition In | Action & Story Event | Subtitle (VI) |
|---|---|---|---|---|---|---|---|---|---|---|
| `v7_01` | `b01` | `0-4s` | 4.0 s | hook | no | Medium low | Omni 720p (4s) | cut | Sorcerer grips young Sử Tướng; purple-black smoke erupts; hard cut to 0.3 s black silence. | Khi một Sử Tướng gục ngã, / ai sẽ bước tiếp? |
| `v7_02` | `b02` | `4-10s` | 6.0 s | act1 | no | Medium | Veo Lite (6s) | fade_black 0.3s | Warm mosquito net: Bà tells Mỵ Châu's story to 5yo Linh; shadow-play princess drops feathers on net. | Từ những đêm nghe bà kể cổ tích, / một số mệnh đã gọi tên Linh. |
| **`v7_03`** | `b04` | `10-18s` | **8.0 s** | act1 | **YES (#1)** | **Medium close-up** | **Veo Lite (8s)** | fade_black 0.3s | Linh kneels before Bà's portrait altar beside cracked plate; lifts jade beads that glow `#2fbfa5` teal and raises eyes with quiet resolve. | Mười năm bà đi xa. / Đêm giỗ, Linh chỉ còn một mình. |
| `v7_04` | `b05` | `18-23s` | 5.0 s | act2 | no | Wide vertigo | Veo Lite (6s trim 5s) | fade_black 0.4s | Vertigo plunge through monochrome ink sky-gate swept by gold coins and votive joss paper (`tín lực`). | Cô rơi vào cõi sinh ra / từ tín lực Dương gian. |
| **`v7_05`** | `b06` | `23-31s` | **8.0 s** | act2 | **YES (#2)** | **Medium-wide** | **Veo Lite (8s)** | fade_black 0.3s | Thanh Giang riverbank: Linh foreground-left (clear face, 38% frame height) reaches up as colossal mossy turtle elder lowers its head and hands her the glowing teal turtle shell. | Tưởng Giới. Tộc Rùa. / Và Linh, Sử Tướng được chọn. |
| **`v7_06`** | `b07` | `31-37s` | **6.0 s** | act2 | **YES (#3)** | **Medium action** | **Veo Lite (6s)** | cut | Mỏ Kim Tiền moonlit road: heavy iron chain whips out of royal money-cart cage toward bandits; Linh foreground-left (clear face, 36% frame height) ducks beside wheel and sprints forward clutching her bag. | Giữa cạm bẫy Mỏ Kim Tiền, / cô phải tự tìm lối sống. |
| `v7_07` | `b08+09` | `37-43s` | 6.0 s | act2 | no | Wide hero | Veo Lite (6s) | cut | Legends rally behind Linh: Chú Cuội, moonlit Chị Hằng, Thạch Sanh, Sơn Tinh, Thủy Tinh, and sweeping ink Phoenix. | Cổ tích xưa nay sống dậy: / Cuội, Thạch Sanh, Sơn Tinh... |
| `v7_08` | `b10+11` | `43-53s` | 10.0 s | act3 | no | Wide -> CU | Veo Lite (6s) + Omni 720p (4s) | fade_black 0.4s | Linh raises turtle shell inside Great Banyan; talismans burn and Kim Quy's eye opens; hard cut to sharp CU of Linh as one teal tear falls reflecting Bà. | Giải cứu Thần Kim Quy để trở về. / Liệu Linh có kịp về nhà? |
| `v7_09` | `b12` | `53-60s` | 7.0 s | end | no | Wide static | Omni 720p (4s) + title post | fade_black 0.3s | Quiet misty banyan + turtle shell on stone; tiny teal sprout unfurls; title `"TƯỞNG GIỚI / ĐỨA CON TRỞ VỀ"` renders cleanly over blank upper-left sky. | *(title card only)* |

**Sum check:** `4.0 + 6.0 + 8.0 + 5.0 + 8.0 + 6.0 + 6.0 + 10.0 + 7.0 = 60.0 s`.

## 3. The 3-Beat Pilot (22.0 s)

Pilot order: **`v7_03` (0.0-8.0 s) -> `v7_05` (8.0-16.0 s) -> `v7_06` (16.0-22.0 s)**.

Why these three beats prove the whole v7 overhaul in one continuous 22.0 s mini-teaser:

1. **Same Linh across three incompatible lighting and action worlds:** warm candlelit interior MCU (`v7_03`) -> cool silver-mist riverbank medium-wide (`v7_05`) -> dark moonlit kinetic road action (`v7_06`).
2. **Sharp faces by framing + native 720p:** every pilot beat keeps Linh at 22-38% of frame height (never 18 px wide dots) and runs native 720p Veo 3.1 Lite (10 credits flat per clip, `research/v7nb3.md:50`).
3. **Complete audio mini-arc (22.0 s):** quiet temple bell + `đàn bầu` grief (`0-7.6 s`) -> `0.4 s` silence breath (`7.6-8.0 s`) -> `trống đồng` + `sáo trúc` + `cồng chiêng` mythic awe (`8.0-16.0 s`) -> driving `trống cái` + sharp iron chain crack (`18.2 s`) + final boom sting (`21.0 s`).
4. **Budget inside cap:** Take 1 = `3 x 10 = 30 credits` (fits in one day's 50 free work credits); worst case 2 takes per beat = `60 credits` (50 free work + <=10 personal Pro reserve). All NB3 bible and keyframe work runs on personal Pro at **0 credits** (cap <=25 NB3 calls vs 75/day 2K Pro limit, `research/v7nb3.md:36`).
