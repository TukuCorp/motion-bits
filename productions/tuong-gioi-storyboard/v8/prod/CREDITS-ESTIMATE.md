# Flow Credits & Image Quota Estimate — Tưởng Giới v8 (`60.0 s`, 11 shots)

- **Approved budget: 100 cr (2026-12-10)** — Expected plan (`90 cr` expected, `100 cr` hard cap; v7 reuse `s02`/`s03`/`s05`; `still+push` `s10`; 0 credits spent in this prep run).
- **Source shot list:** `productions/tuong-gioi-storyboard/v8/prod/shots-v8.json` (11 shots across 10 beats, `60.0 s` exact).
- **Headline (default plan with v7 pilot reuse + `s10` `still+push`):**
  - **Low:** **70 Flow credits** (7 takes) · **15 NB3 calls** (0 cr) · **0 agy image calls**
  - **Expected:** **90 Flow credits** (9 takes) · **22 NB3 calls** (0 cr) · **0 agy image calls**
  - **High:** **170 Flow credits** (17 takes, incl. 2 takes on all new shots + optional reshoots on `s02`/`s05` + optional F2V on `s10`) · **36 NB3 calls** (0 cr) · **0 agy image calls**
  - **v7 pilot reuse savings:** reusing `v7_03`, `v7_05`, `v7_06`, and `linh_sheet.png` saves **30 Flow credits** (3 takes) and **7–11 NB3 calls** immediately.

---

## 1. Verified Unit Prices & Quota Sources

Every rate below traces to a verified source `file:line` in this repository (live Flow Settings must still be read before clicking Approve per `plans/2026-12-10-tg-v7-workflow.md:36`).

| Item | Unit Price / Quota | Account | Exact Source (`file:line`) |
|---|---|---|---|
| **Veo 3.1 Lite F2V (native 720p, 8 s only)** | **10 credits flat** per 8 s clip (non-Ultra); trim shorter slots in assembly | `/u/0` work first, then `/u/1` Pro | `.coop/tg-v7/research/v7nb3.md:50` (`"All other users: 10 credits"`); `productions/tuong-gioi-storyboard/v7/lanes/v7flow/NOTES.md:10` (live UI refused 6 s: `"only supports 8-second videos"`, confirmed 8 s = 10 cr); `productions/tuong-gioi-storyboard/v7/CREDITS.md:4,24,26` |
| **Omni 1.2 Flash native 720p** *(not used as default)* | **3 credits/sec** (4 s = 12 cr; 6 s = 18 cr; 11–15 s = 6 cr/s) | `/u/0` or `/u/1` | `.coop/tg-v7/research/v7nb3.md:49` (`"720p: 3 credits per second"`); `plans/2026-12-10-tg-v7-workflow.md:43`; `v7/lanes/v7flow/NOTES.md:10` (live quote: 6 s = 18 cr) |
| **Omni 1.2 Flash 360p + Pro upscale** *(Pro-only non-face opt.)* | **1 credit/sec** (4 s = 4 cr) + **0 credits** upscale ≤10 s (subscribers only) | `/u/1` Pro **ONLY** (never `/u/0`) | `.coop/tg-v7/research/v7nb3.md:47,49` (`"360p: 1 credit per second"`, `"Subscribers: up to 1080p = 0 credits"`); `plans/2026-12-10-tg-v7-workflow.md:44` |
| **Nano Banana 3 (NB3) native 2K image gen/edit** | **0 Flow credits**; **75 calls/day native 2K**, 150/day 1K (24 h rolling; no 2K on free plan); Image Extract 30/day | `/u/1` Pro **ONLY** | `.coop/tg-v7/research/v7nb3.md:36` (`"All image generations and upscales in Google Flow currently cost 0 credits"`, `"NB3 native 2K: not available no plan, 75/day Plus+Pro"`); `plans/2026-12-10-tg-v7-workflow.md:40-41`; `v7/lanes/v7bible/NOTES.md:9-12` (9 calls = 0 cr) |
| **Failed / safety-filtered generations** | **0 net credits** (refunded within ~1 hour) | Both | `.coop/tg-v7/research/v7nb3.md:52` (`"those credits are returned to you within one hour"`) |
| **Work free account pool (`/u/0`, `tah@allotropevc.com`)** | **50 credits/day**, no rollover, refreshes 24 h after first spend; peak-hour video blocks ~14:00–17:00 UTC | `/u/0` | `.coop/tg-v7/research/v7nb3.md:48` (`"50 Google Flow credits per day"`, no rollover, peak blocks); `v7/CREDITS.md:8,23` (last read on 2026-12-10: **8 cr** remaining) |
| **Personal AI Pro pool (`/u/1`, `tukumalu91@gmail.com`)** | **+1,000 credits/month** (+ daily 50, no rollover) | `/u/1` | `.coop/tg-v7/research/v7nb3.md:48` (`"Pro +1,000"`); `v7/CREDITS.md:19,24` & `v7/PILOT.md:26` (last read on 2026-12-10 after v7 pilot: **900 cr** remaining) |
| **Audio, ASS subtitles, HyperFrames `s10`, YouTube upload** | **0 Flow credits** | Local / `flowmusic.app` free | `plans/2026-12-10-tg-v7-workflow.md:15-18,57-59` |
| **agy built-in image tool** *(NOT used — 0 calls)* | `~8–10 images per 5 h` (brief-stated); weekly-capped until ~2026-12-15 (repo) | agy | `.coop/tg-v8prod/00-brief.md:18` (`~8-10 per 5 h`); `.coop/tg-v7/00-brief.md:21` & `plans/2026-12-10-tg-v7-workflow.md:108` (weekly cap until ~2026-12-15) |

*Why Veo 3.1 Lite 8 s (10 cr flat) beats Omni 1.2 Flash 720p on every short shot (`s04` 4 s, `s09b` 3 s):* Omni 720p at `3 cr/s` costs **12 cr** for 4 s (and 15 cr for 5 s), whereas Veo 3.1 Lite 8 s costs **10 cr flat** (`v7nb3.md:49-50`) and trims cleanly in `ffmpeg` assembly.

---

## 2. Per-Shot Flow Video Credit Breakdown (Recomputes Exactly)

All rows match `productions/tuong-gioi-storyboard/v8/prod/shots-v8.json` (`takes_planned`). Total row is the exact column sum.

| Shot | Beat | Dur (s) | Method & Trim / v7 Reuse | Unit Cr | Low Takes | Low Cr | Exp Takes | Exp Cr | High Takes | High Cr |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `s01` | `b01` | 6.0 | New `F2V` · Veo Lite 8s (trim `0.00–6.00 s`) | 10 | 1 | 10 | 1 | 10 | 2 | 20 |
| `s02` | `b02` | 7.0 | **Reuse `v7_03_t1.mp4`** (trim `0.00–7.00 s`; High = 1 opt. reshoot) | 10 | 0 | 0 | 0 | 0 | 1 | 10 |
| `s03` | `b03` | 7.0 | **Reuse `v7_05_t1.mp4`** (trim `0.93–7.93 s`; exact match) | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| `s04` | `b04` | 4.0 | New `F2V` · Veo Lite 8s (trim `0.00–4.00 s`) | 10 | 1 | 10 | 1 | 10 | 2 | 20 |
| `s05` | `b05` | 5.0 | **Reuse `v7_06_t1.mp4`** (trim `0.80–5.80 s`; High = 1 opt. reshoot) | 10 | 0 | 0 | 0 | 0 | 1 | 10 |
| `s06` | `b06` | 6.0 | New `F2V` · Veo Lite 8s (trim `0.00–6.00 s`) | 10 | 1 | 10 | 1 | 10 | 2 | 20 |
| `s07` | `b07` | 5.0 | New `F2V` · Veo Lite 8s (trim `0.00–5.00 s`; multi-figure fight) | 10 | 1 | 10 | 2 | 20 | 2 | 20 |
| `s08` | `b08` | 5.0 | New `F2V` · Veo Lite 8s (trim `0.00–5.00 s`) | 10 | 1 | 10 | 1 | 10 | 2 | 20 |
| `s09a` | `b09` | 5.0 | New `F2V` · Veo Lite 8s (trim `0.00–5.00 s`; climax seal SFX) | 10 | 1 | 10 | 2 | 20 | 2 | 20 |
| `s09b` | `b09` | 3.0 | New `F2V` · Veo Lite 8s (trim `0.00–3.00 s`; face/tear CU) | 10 | 1 | 10 | 1 | 10 | 2 | 20 |
| `s10` | `b10` | 7.0 | `still+push` NB3 2K + HyperFrames `_title_paths.svg` (High = 1 opt. F2V) | 10 | 0 | 0 | 0 | 0 | 1 | 10 |
| **TOTAL** | **10 beats** | **60.0** | **7 new F2V + 3 v7 reuse + 1 `still+push`** | — | **7** | **70** | **9** | **90** | **17** | **170** |

### Optional Scope Trade-Offs (Outside the Default Table Above)

| Option | Delta vs Default | Resulting Low / Exp / High Credits | Notes |
|---|---|---|---|
| **No v7 reuse (shoot `s02`, `s03`, `s05` fresh too)** | `+30 cr` Low/Exp, `+40 cr` High (2 takes each on all 10 F2V + 1 on `s10`) | **100 / 120 / 210 cr** | Only needed if user rejects the minor `v7_03`/`v7_06` continuity deltas listed in §4. |
| **Merge `b09` into 1×8 s clip (no `s09a`/`s09b` split)** | `-10 cr` Low/Exp, `-20 cr` High | **60 / 80 / 150 cr** | Saves 10–20 cr but packs seal-breaking + close-up tear into one clip, risking smaller/softer face. |
| **Wide `s04` via Omni 360p 4 s + free Pro upscale** | `-6 cr` per take on `s04` (`4 cr` vs `10 cr`) | **64 / 84 / 158 cr** | Allowed ONLY on Personal Pro `/u/1` (`v7nb3.md:47`); Linh is `small` here, though Veo Lite 720p keeps sharper ink lines. |

---

## 3. Which Account Pays (Work `/u/0` 50/day First → Personal Pro `/u/1`)

Policy (`plans/2026-12-10-tg-v7-workflow.md:42,49`; `.coop/tg-v7/research/v7nb3.md:48`): always check `/u/0` live balance first (`50/day`, no rollover), spend `/u/0` down to `<10 cr` (outside ~14:00–17:00 UTC peak blocks), then route overflow to Personal Pro `/u/1` (last observed balance: **900 cr** after v7 pilot, `v7/CREDITS.md:19`).

| Shooting Schedule | Low (`70 cr`) Split | Expected (`90 cr`) Split | High (`170 cr`) Split | Personal `/u/1` Balance After (Exp) |
|---|---|---|---|---:|
| **A. 1-day shoot after `/u/0` daily reset** (`50 cr` fresh on `/u/0`) | `/u/0`: **50** · `/u/1`: **20** | `/u/0`: **50** · `/u/1`: **40** | `/u/0`: **50** · `/u/1`: **120** | **860 cr** (from 900) |
| **B. 1-day shoot TODAY if `/u/0` still has `8 cr`** (`v7/CREDITS.md:8`) | `/u/0`: **0** · `/u/1`: **70** | `/u/0`: **0** · `/u/1`: **90** | `/u/0`: **0** · `/u/1`: **170** | **810 cr** (from 900) |
| **C. 2-day free-first shoot** (`50/day × 2` on `/u/0`) | `/u/0`: **70** · `/u/1`: **0** | `/u/0`: **90** · `/u/1`: **0** | `/u/0`: **100** · `/u/1`: **70** | **900 cr** (0 Pro spent!) |

**Recommended:** Schedule **C** (2 days on `/u/0`, e.g., 5 takes Day 1 + 4 takes Day 2) keeps Personal Pro untouched at **900 cr** for Expected (`90 cr`), or Schedule **A** finishes in one sitting for only **40 cr** from Personal Pro.

---

## 4. Reused v7 Pilot Assets (`v7_03`, `v7_05`, `v7_06`, `linh_sheet.png`)

All three v7 pilot clips are verified native `1280x720`, 24 fps, `7.930 s`, visually strip-inspected and accepted on Take 1 (`v7/lanes/v7flow/NOTES.md:19-29`).

| v8 Shot | v7 Source Clip | Trim Span (`s`) | Match & Continuity Notes | Savings |
|---|---|---|---|---|
| `s02` (`b02`, 7.0 s) | `v7/lanes/v7flow/v7_03_t1.mp4` | `0.00–7.00` | Matches 15yo Linh MCU, ancestor altar, grandma portrait, cracked plate, glowing `#2fbfa5` jade beads. **Minor delta:** crossbody strap visible on shoulder (bag off-frame) and wooden wall instead of open lake doorway (`v8/beats-v8.json:54-55`). High column reserves `+10 cr` if user prefers a clean reshoot. | **10 cr** + 2 NB3 calls |
| `s03` (`b03`, 7.0 s) | `v7/lanes/v7flow/v7_05_t1.mp4` | `0.93–7.93` | Exact match: misty Thanh Giang riverbank, colossal mossy elder lowering glowing `#2fbfa5` carved shell into Linh's hands, two elders behind. Trimming the first `0.93 s` keeps the handover landing at clip end. | **10 cr** + 2–3 NB3 calls |
| `s05` (`b05`, 5.0 s) | `v7/lanes/v7flow/v7_06_t1.mp4` | `0.80–5.80` | Exact match: Mỏ Kim Tiền night road, cart wheel, covered cage, iron chain whip knocking bandits back, bronze drum, watchtowers, Linh clutching `#2fbfa5` shell bag and sprinting. `0.80–5.80 s` sits strictly inside the verified clean span `0.00–6.00 s` before the direction reversal (`v7flow/NOTES.md:21,23`). **Residual caveat:** framing drifts slightly wider during sprint (`v7flow/NOTES.md:29`); High column reserves `+10 cr` if reshoot desired. | **10 cr** + 2–3 NB3 calls |
| All new shots | `v7/lanes/v7bible/linh_sheet.png` | — | Approved 4-view Linh master sheet (`1920x1080`, `v7/lanes/v7bible/NOTES.md:28`) reused directly as NB3 reference. | **0 cr** + 1–3 NB3 calls |

---

## 5. NB3 Image Call Budget vs. Flow Pro Quota & agy Image Quota

Every new F2V shot needs `1 start + 1 end` NB3 call (`pose_check.py` bg SSIM ≥ 0.80, changed_frac 0.02–0.35; `v7/lanes/v7bible/NOTES.md:37-46`). In v7, 2 of 3 pilot starts needed 1 framing retry (`9` total calls for `7` base images = ~29% retry overhead, `v7bible/NOTES.md:12-21`).

| Asset / Shot | Base NB3 Calls | Low Calls | Exp Calls | High Calls | Flow Credits |
|---|---|---:|---:|---:|---:|
| `linh_sheet.png` (reused from v7) | 0 | 0 | 0 | 0 | 0 |
| `s01` (`b01` start + end) | 2 | 2 | 3 | 4 | 0 |
| `s02` (reused `v7_03`; High = reshoot pair) | 0 | 0 | 0 | 2 | 0 |
| `s03` (reused `v7_05`) | 0 | 0 | 0 | 0 | 0 |
| `s04` (`b04` start + end) | 2 | 2 | 3 | 4 | 0 |
| `s05` (reused `v7_06`; High = reshoot pair) | 0 | 0 | 0 | 2 | 0 |
| `s06` (`b06` start + end) | 2 | 2 | 3 | 4 | 0 |
| `s07` (`b07` start + end) | 2 | 2 | 3 | 4 | 0 |
| `s08` (`b08` start + end) | 2 | 2 | 3 | 4 | 0 |
| `s09a` (`b09` Part A start + end) | 2 | 2 | 3 | 4 | 0 |
| `s09b` (`b09` Part B start + end) | 2 | 2 | 2 | 4 | 0 |
| `s10` (`b10` poster start; High = +retry +opt. F2V end) | 1 | 1 | 2 | 4 | 0 |
| **TOTAL NB3 Calls (`/u/1` Pro)** | **15** | **15** | **22** | **36** | **0** |

### Quota Comparison: Flow NB3 Pro vs. agy Built-in Image Tool

| Image Route | Quota Limit | Source | 15–36 Keyframes Fit? | Planned Calls |
|---|---|---|---|---:|
| **Flow NB3 native 2K (`/u/1` Pro)** | **75 calls / 24 h** (150/day 1K), **0 Flow credits** | `.coop/tg-v7/research/v7nb3.md:36`; `plans/2026-12-10-tg-v7-workflow.md:40` | **Yes — 1 single day** (Low 20.0%, Exp 29.3%, High 48.0% of daily cap) | **15–36** |
| **agy built-in image tool** | `~8–10 calls / 5 h` (brief-stated); weekly-capped until ~2026-12-15 (repo) | `.coop/tg-v8prod/00-brief.md:18`; `.coop/tg-v7/00-brief.md:21`; `workflow.md:108` | **No — bottlenecked** (would require 2–4 five-hour windows AND hits weekly cap) | **0** |

---

## 6. Decision Questions for User Approval (Before Any Spend)

1. **Approve default budget (`90 cr` Expected, `70–170 cr` range; 0 cr NB3)?**
2. **Account schedule preference:** 2-day free-first on `/u/0` (`0` personal Pro credits spent for Expected) vs. 1-day shoot (`40–90` personal Pro credits)?
3. **Confirm v7 reuse (`v7_03` → `s02`, `v7_05` → `s03`, `v7_06` → `s05`)** or flag any of `s02`/`s05` for a `+10 cr` reshoot?
4. **Confirm `b09` two-shot split (`s09a`+`s09b`) and `s10` `still+push` (0 cr)** vs. single-clip `b09` (`-10 cr`) or animated `s10` (`+10 cr`)?
