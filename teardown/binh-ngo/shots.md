# Bình Ngô Đại Chiến | Tiền Truyện — teardown (td-binhngo)

Source: `https://www.youtube.com/watch?v=sMeWmUlzz74` (VERIFIED, `source/binh-ngo/post.md`)
Local source: `source/binh-ngo/source.mp4` — VERIFIED downloaded file.
Keyframes: `teardown/binh-ngo/frames/shot_001.jpg` … `shot_018.jpg` (18 frames, VERIFIED on disk; each is labelled in `contact.jpg`).
Contact sheet: `teardown/binh-ngo/contact.jpg` (1920×1920, 3×6 grid, VERIFIED — viewed).

Evidence labels used throughout: **VERIFIED** = observed in downloaded file / frames / metadata / subtitles. **CLAIMED** = creator's published description, credits or subtitle wording. **UNVERIFIED** = my inference/hypothesis (camera moves and animation technique are mostly inferred from sampled frames, not from production sources). **NOT FOUND** = searched, not present.

> Duration is 582 s = 9m42s, i.e. > 3 minutes (VERIFIED). Per the brief: full-video act structure is summarised in §3, and the detailed shot table (§6) covers the opening (S001–S005), one 90-second showcase window, and the ending. Showcase chosen: **05:42–07:12 (342–432 s)** — the Đinh Lễ / Nguyễn Xí hero-introduction sequence (shots S039–S056). Rationale (VERIFIED from frames + subtitles): it is the densest *learnable* showcase in the film — map beat, two full character/typography introductions (eye close-up + calligraphy, sword pose, teal-accent cavalry charge, arrow transition, second portrait, full-body hero reveal, Thần Khuyển dog-pack action including a leaping attack). The faster 09:05–09:26 finale sting is mostly sub-second flash montage/reused imagery with heavy blur, so it teaches less craft per second; it is still tabled as the ending (§6.3).

---

## 1. Media facts (VERIFIED — ffprobe on `source.mp4`)

| Fact | Value |
|---|---|
| Duration | 582.03 s (9m42s) |
| Video codec | AV1 Main (`av01`), yuv420p, BT.709 |
| Resolution | 2520×1080 |
| Aspect ratio | 7:3 = 2.33:1 (display), no letterbox bars — the image itself is ultrawide (VERIFIED in frames) |
| Frame rate | 24000/1001 ≈ 23.976 fps |
| Video bitrate | ≈1.71 Mb/s; file 133,937,701 bytes (≈128 MiB) |
| Audio | AAC-LC, 44.1 kHz, stereo, ≈128 kb/s |
| Streams | 1 video + 1 audio; no subtitle stream burned/embedded in file (VERIFIED — subs were fetched separately as `.vtt`) |
| Download format | `bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]` → format 400 (AV1 2520×1080) + 140 (VERIFIED from yt-dlp log) |

Scene detection (VERIFIED, ffmpeg `select='gt(scene,0.3)'`): **103 cut points → 104 detected shots**; mean shot length 5.60 s, median 2.56 s, min 0.08 s, max 41.54 s. Cut density is very uneven: quiet, long painted shots early/mid-film (e.g. 120–210 s has only ~3 cuts), then accelerating — 360–390 s: 10 cuts, 450–480 s: 9 cuts, **540–570 s: 24 cuts** (finale sting, VERIFIED counts from `analysis.json`).

Caveat (VERIFIED): several "shots" detected at 0.3 are actually *intra-shot morphs* — a single detected shot (e.g. S002, S004, S042, S053) contains ink-bleed transforms between different compositions (see motion-probe frames in `_mb/binh-ngo/motion_contact.jpg`). The true number of distinct compositions is higher than 104.

## 2. Audio profile

- **Integrated loudness −11.7 LUFS, loudness range 4.7 LU, true peak +1.0 dBFS** (VERIFIED, ffmpeg `ebur128`). This is loud and compressed for a trailer-like piece; LRA low −14.2 / high −9.5 LUFS.
- **Per-30 s windows** (VERIFIED, `volumedetect`): mean volume sits between −16.1 and −12.1 dBFS for 00:00–09:00 with max ≈0.0 dBFS in every window — i.e. a near-continuous loud wall with no quiet passages until the end. The loudest window is **09:00–09:30 (mean −10.7 dBFS)** = finale sting. The last window (09:30–end, only ~12 s of audio) drops to mean −30.3 dBFS — the title/logo tail.
- **Silence** (VERIFIED, `silencedetect` noise=−40 dB, ≥0.8 s): only 2 silence starts in the whole file, at 575.6 s and 576.9 s (final logo beat). There are effectively no silent pauses.
- **Narration/VO is present throughout** (VERIFIED): Vietnamese subtitles run continuously from 00:13 to 09:26, in a historian-narrator voice; quoted speech is punctuated as direct quotation in the cues (e.g. Trương Phụ at 01:26–01:32, Hoàng Phúc at 02:04–02:13, Lý Triện's maxim at 08:13–08:19) (VERIFIED subtitle text; CLAIMED wording).
- **Voice credit** (CLAIMED, description): *"Lồng tiếng: Đạt Phi — Thu âm: Đạt Phi Media"* (voice: Đạt Phi). Whether the narration and the quoted lines are one performer or several is **NOT FOUND** in the metadata (UNVERIFIED either way).
- **Music** (CLAIMED, description): *"Tài trợ âm nhạc: Epic Music Vn"* (music sponsor: Epic Music Vn); sound design credited to Đặng Tuấn Phong, Quách Đình Nhân (CLAIMED). Genre/instrumentation (orchestral-epic vs. traditional Vietnamese instruments/drums): **NOT FOUND** in metadata. From the loudness profile alone (VERIFIED) the mix is trailer-dense and peak-limited; a specific instrumentation claim would be UNVERIFIED, so I do not assert one.
- **SFX**: war/battle/action cues in the narration coincide with impacts in the finale window (VERIFIED timing coincidence only). Individual SFX identification is NOT FOUND/UNVERIFIED without listening transcription — not attempted.

## 3. Full-video act structure (summary, since > 3 min)

Narrative beats below are **VERIFIED from the Vietnamese subtitle track** (cue timestamps) and cross-checked against sampled frames; historical interpretation is the film's own (CLAIMED).

1. **00:00–00:56 — Fall of Hồ, false banner.** Ink battlefield (S002) morphs into the *"Phù Trần diệt Hồ"* (support the Trần, destroy the Hồ) flag; narration: after the Hồ collapse, Minh forces raise that banner to annex Đại Việt as Giao Chỉ. A red-veined ink map follows (S003/S004, VERIFIED frames).
2. **00:56–01:47 — Hậu Trần risings fail; Trương Phụ's "iron and blood" terror.** Villain portraits with calligraphy + seal (e.g. Trương Phụ at ~01:15, VERIFIED probe frame). Narration covers Giản Định Đế / Trùng Quang Đế (1407–1414) and Trương Phụ's cultural-erasure campaign.
3. **01:47–03:42 — The gọng kìm (pincer): Đồng hoá vs. bạo ngược.** Hoàng Phúc's assimilation policy, Trần Hiệp's harsher version, Thái Phúc the moderate; Mã Kỳ/Lý Lượng extortion. Portrait cards per figure (VERIFIED frames at 02:30, 02:45, 03:00).
4. **03:42–04:58 — Oppression montage; then Lam Sơn rises (Jan 1418).** Armies in mist, blood fields (VERIFIED frames 03:45–04:45); Lê Lợi raises the banner at Lam Sơn, three retreats to Chí Linh, tactical truces.
5. **04:58–05:42 — Lam Sơn ascendant; the northern expedition (autumn 1426).** Territory maps turn teal from the south (VERIFIED frames 05:00–05:45); three army wings defined.
6. **05:42–07:12 — SHOWCASE: hero introductions.** Wing 2: Đinh Lễ (Thiết Đột cavalry) then Nguyễn Xí (Thần Khuyển dog troops). Detailed in §6.2.
7. **07:16–08:38 — Wing 3: Lý Triện's ambush at Đông Quan.** Forest ambush, maxim card *"Tự do sao có thể trông chờ kẻ địch ban phát. Tự do phải do chính tay mình giành lấy"* ("Freedom cannot be awaited as the enemy's gift; freedom must be seized by our own hands", CLAIMED line, subtitle 08:13–08:16, VERIFIED timing). Vương Thông's 50,000 reinforcements called up.
8. **08:39–09:26 — Finale sting: Tốt Động–Chúc Động teased.** "6,000 against 100,000" (CLAIMED narration). Shots accelerate to 0.1–0.5 s flashes (S081 onward, VERIFIED), eagle/feather motif (contact #16), heavy motion blur.
9. **09:26–09:42 — Title + production card.** *BÌNH NGÔ ĐẠI CHIẾN / COMING SOON 2020* (VERIFIED frame #17), then *Việt Sử Kiêu Hùng* logo + sponsor marks (VERIFIED frame #18).

## 4. Visual Craft Bible

### 4.1 Art style & rendering (VERIFIED from frames shot_001–018)
- **Digital ink-wash painting** (thủy mặc-like): smoky greyscale washes, dry-brush streaks, splatter and paper grain visible at full res (e.g. shot_005 eye, shot_006 sword pose). NOT flat vector, NOT cel-shaded 2D, NOT 3D-toon (VERIFIED absence in frames).
- **Linework**: no uniform outline. Forms are built from brush edges — thick loaded-brush blacks against feathered grey wash; contours dissolve into mist at edges. Detail is painterly texture (lamellar armour rows, fur strokes, bristle marks) rather than line hatching.
- **Shading**: value-based wash shading (big soft gradients in smoke/mist) + hard white highlights on metal (helmet, blade). Mostly monochrome; colour is rationed to two accents (see §4.2).
- **Texture/grain**: visible paper/canvas tooth and dry-brush drag in skies and smoke (VERIFIED shot_001, shot_006); film grain itself is minimal — the grain is *in the painting*.
- **Animation character** (UNVERIFIED inference, supported by start/mid/end samples in `_mb/binh-ngo/motion_contact.jpg`): paintings are animated with (a) slow pan/zoom ("Ken Burns") across very large illustrations, (b) **ink-bleed morph dissolves** where one composition bleeds into the next inside a single detected shot (S002 ink→swords→flag; S004 figures→flag→duel; S042 face→masked eye→cavalry), and (c) some genuinely animated action segments (cavalry charge S044–S052, dog leap S056) that read as limited/frame-by-frame painting animation with smear and motion-blur streaks. Whether the source tool was Spine/AE bone-rigged cutout vs. hand-drawn frame-by-frame vs. paint-and-transform in an editor is **NOT FOUND** (no software named in description/comments fetched). The morphs could be produced by either a paint-program timeline or AE-style layer transforms + masks (UNVERIFIED).

### 4.2 Colour palette (VERIFIED — script `_mb/binh-ngo/palette.py` + `palette_accents.py` over the 18 keyframes)
Dominant greys (quantized bins; % of sampled pixels):

| Hex | % | Role |
|---|---|---|
| `#101010` | 18.8% | Near-black wash/shadow masses, title-card ground |
| `#303030` | 15.7% | Dark armour, hair, night portraits |
| `#B0B0B0` | 10.2% | Mist/lit smoke mid-light |
| `#909090` | 9.5% | Mid wash |
| `#707070` | 9.4% | Mid-dark wash |
| `#505050` | 8.3% | Shadow wash |
| `#D0D0D0` | 7.7% | Pale sky/paper light |
| `#F0F0F0` | 3.0% | Paper white, blade/metal highlights |

Accents — only **2.5% of sampled pixels are saturated at all** (VERIFIED), which is the single most important palette fact: the film reads as monochrome, and the two accents carry faction meaning.

| Hex (sampled) | Faction/role |
|---|---|
| `#701010`, `#501010`, `#703030` (deep blood reds) | Ming/enemy, blood, villain cards; also the finale title's red second line |
| `#10B090`, `#107070`, `#109070` (teal) | Lam Sơn heroes: scarves/ribbons, army arrows on maps, flags — hero-side marker (VERIFIED correlation across frames #03, #06, #12–14) |

Mood shifts (VERIFIED): early acts are cold grey with red intrusions; hero acts add teal progressively (maps fill teal south→north); the finale sting flips to a blood-red wash (contact #16 neighbour frames, probe 09:15) before the black title card.

### 4.3 Character design & silhouettes (VERIFIED in frames)
- **Proportions**: heroic-realistic, slightly elongated; faces are the detail peak (eye close-up #05 is near-photographic painterly), bodies often dissolve into wash/silhouette at distance.
- **Costume/armour**: lamellar plate rows (VERIFIED #15 soldier), Ming helmets with bristle/plume silhouettes, fur-trimmed hero gear (Đinh Lễ #06), teal scarf/ribbon as hero signature (VERIFIED #06, #13, #14).
- **Villains vs heroes**: villains get grotesque, heavy, mask-like faces with bared teeth (probe 01:15–01:45) and red wash; heroes get cleaner, calmer faces and teal accents (UNVERIFIED reading of intent, VERIFIED visual contrast).
- **Motion language** (UNVERIFIED inference from samples): rigid painted figures carried by camera moves and morphs; fast action (horses #07/#08, dog #15) uses stretched poses, speed-line wash trails and impact smears rather than squash-and-stretch cartooning. No chibi/super-deformed frames observed (VERIFIED absence in sampled frames).

### 4.4 Camera & transitions (mixed VERIFIED/UNVERIFIED)
- VERIFIED framing changes inside single detected shots: S043 pulls back from head/sword close-up (368 s) → full hero (370 s) → hero + spear army foreground (372 s): a slow zoom-out/pull-back reveal. S053 goes back-view with teal scarf (393 s) → portrait + calligraphy over blade (402 s) → standing full body (411 s): morph/dissolve sequence (VERIFIED composition changes; exact camera path UNVERIFIED).
- Dominant grammar (UNVERIFIED synthesis): slow push-in on portraits, pull-back reveals, lateral pans across battle panoramas and maps; whip/blur transitions in the cavalry flurry (S045–S052, eight detected cuts in 13 s, VERIFIED timing) and the finale sting.
- Transitions (VERIFIED beginnings/ends sampled): hard cuts in action flurries; **ink-bleed/mist dissolves** between compositions (S002, S004); **projectile wipes** — arrows cross the frame (S049–S052, #11) as a graphic transition device; fade to black before the title (probe 09:00 black frame, VERIFIED); the finale uses flash frames + blur whips at 0.1–0.5 s (VERIFIED shot durations S088–S103).
- Impact/camera shake: NOT directly measurable from stills — **UNVERIFIED**; the blurred frames (#09 hand/spear, finale probes) are consistent with fast pans rather than shake.

### 4.5 Typography & framing (VERIFIED)
- **Framing**: full-bleed 2.33:1, no bars, no safe-area graphics. Subtitles (when present on YouTube) are player captions, not burned in — the downloaded file has no caption stream (VERIFIED ffprobe).
- **Character cards**: handwritten brush-style Latin/Vietnamese name (e.g. "Đinh Lễ" #05, "Nguyễn Xí" #12) in white/black brush script beside the portrait, with a tiny coloured seal/stamp at the name's corner (teal seal on hero cards, red on villain cards — VERIFIED in #05/#12 and probe frames).
- **Maps**: hand-drawn ink maps with mountain hatching, red label "ĐÔNG QUAN", teal/red army arrows (VERIFIED #02/#03).
- **Title card** (#17): *BÌNH NGÔ ĐẠI CHIẾN* in two lines, distressed metallic serif caps; line 1 silver-grey, line 2 blood-red; the "I" of CHIẾN extends into a sword/drip; *"COMING SOON / 2020"* small caps below. (VERIFIED frame.) Font name: NOT FOUND — do not claim a specific typeface.
- **End card** (#18): *"MỘT SẢN PHẨM CỦA ĐUỐC MỒI"* (a production of Đuốc Mồi) over a red brush logo *"Việt Sử Kiêu Hùng"* with sponsor marks row (VERIFIED frame; CLAIMED sponsor identities as printed).

## 5. Creator / process clues (from `source/binh-ngo/post.md`)
- Project/studio (CLAIMED): **Việt Sử Kiêu Hùng**, channel **Đuốc Mồi**, upload **2020-03-01** (VERIFIED metadata). This *Tiền Truyện* (prequel) was a connector/teaser for the then-upcoming main episode and the final crowdfunding campaign (CLAIMED description).
- Credits (CLAIMED): director & editor Kỷ Thế Vinh; art director Lê Vũ Quang; artists Lê Vũ Quang, Diệp Xương Vĩ, Hoàng Hưng, Hồng Mừng, Black Star; animation Kỷ Thế Vinh, Nguyễn Bá Nhuận; voice Đạt Phi; music sponsor Epic Music Vn; sound Đặng Tuấn Phong, Quách Đình Nhân.
- **Software/engine/tool names: NOT FOUND** in the description (searched for Spine/AE/Moho/Blender/Toon Boom/Premiere/etc.). Top comments were not fetched (optional in the brief) — tool claims from comments: NOT FOUND.

## 6. Shot table

Times are global detected-shot boundaries (VERIFIED, `gt(scene,0.3)`). "Camera" and "Technique" columns are UNVERIFIED inferences from start/mid/end frame samples unless marked VERIFIED.

### 6.1 Opening (S001–S005, 00:00–00:48)

| Shot | Start–End | Dur | On-screen action | Camera (UNVERIFIED) | Lighting / palette | Transition in/out | Likely technique (UNVERIFIED) |
|---|---|---|---|---|---|---|---|
| S001 | 00:00.00–00:00.33 | 0.33 s | Black frame / fade-in start (VERIFIED probe 00:00 black) | static | black | fade-in | fade |
| S002 | 00:00.33–00:24.86 | 24.52 s | Ink battlefield in mist: broken spears/banners emerge (00:15 frame #01), morph to swords stuck in hills, end on tattered "PHU TRAN DIET HO" flag (motion probe 01/12/24 s, VERIFIED compositions) | slow push-in over morphing painting | high-key grey wash, black accents | ink-bleed morphs inside shot; cut out | paint-and-morph sequence: digital ink painting with bleed dissolves (bone-rig vs frame paint NOT FOUND) |
| S003 | 00:24.86–00:33.28 | 8.43 s | Ink map of Đại Việt, red vein-like routes appear (#02) | slow zoom/pan on map | grey map, red routes | cut in; cut out | static painting + animated route drawing (mask reveal likely) |
| S004 | 00:33.28–00:45.38 | 12.1 s | Figures dissolve in white wash → white flag with red character foreground → two warriors duel with spear, red splash (motion probe) | push-in / pan right | white-negative space, red duel splash | ink morph inside; cut out | morphing painting sequence |
| S005 | 00:45.38–00:48.63 | 3.25 s | Duel continues / next battle beat (probe 00:45 still duel) | fast pan likely | red/black on grey | cut | limited painted action |

### 6.2 Showcase (S039–S056; window 05:42–07:12 inside S039–S056)

Narration anchor (VERIFIED subtitles): 05:42 wing-2 introduction begins; Đinh Lễ named/introduced 05:55–06:17 ("Thiết Đột quân!"); Nguyễn Xí 06:36–07:12 with Thần Khuyển troops.

| Shot | Start–End | Dur | On-screen action | Camera (UNVERIFIED) | Lighting / palette | Transition | Likely technique (UNVERIFIED) |
|---|---|---|---|---|---|---|---|
| S039 | 05:36.34–05:50.98 | 14.64 s | Ink map, teal arrows move north toward "ĐÔNG QUAN" (#03 at 05:45); near end a red/black figure with disc bleeds in (motion probe 350 s) | pan/zoom across map, then morph | grey map, teal arrows, red intrusion at end | ink-bleed morph to red figure | map painting, animated arrows; morph dissolve |
| S040 | 05:50.98–05:51.85 | 0.88 s | Flash beat inside red-figure transition (timing VERIFIED; content sampled at 352.5 s = #04 red combat close) | whip/static | red/black | hard cut/flash | painted action flash |
| S041 | 05:51.85–05:53.48 | 1.63 s | Red/black combat grapple, blood splash (#04) | fast pan | saturated red burst on grey | cut | limited frame painting, smear |
| S042 | 05:53.48–06:07.49 | 14.01 s | Hero intro card: male face close (05:54) → masked eye extreme close-up with brush calligraphy "Đinh Lễ" + teal seal (#05, 06:00) → mounted warrior with teal accents (06:07) (VERIFIED compositions) | push-in on eye, then morph/pan to rider | dark portrait, white brush text; teal seal | morph inside shot | portrait painting + type reveal; morph sequence |
| S043 | 06:07.49–06:12.37 | 4.88 s | Đinh Lễ raises huge curved sword, teal ribbon flares (#06 at 06:10); pull-back reveals spear army foreground (06:12) | **slow zoom-out/pull-back (VERIFIED framing change)** | pale wash sky, black figure, teal ribbon | cut in; pull-back reveal out | large painting + camera move; ribbon may be separately animated layer (UNVERIFIED) |
| S044 | 06:12.37–06:18.67 | 6.30 s | Cavalry charge left→right, hero on horse leads, archer follows (#07) | tracking pan right | grey mist, teal hero marker | cut | painted action, layered parallax slides likely |
| S045 | 06:18.67–06:20.71 | 2.04 s | Cavalry continues through water/mist, horses lowered (#08) | pan right, slight push | desaturated grey | cut | limited action painting |
| S046 | 06:20.71–06:21.67 | 0.96 s | Charge flash beat (timing VERIFIED) | whip | grey blur | cut | smear/whip transition frames |
| S047 | 06:21.67–06:23.84 | 2.17 s | Extreme close: gauntleted hand gripping spear shaft (#09) | fast push-in | dark metal, grey | cut | detail insert painting |
| S048 | 06:23.84–06:24.26 | 0.42 s | Flash beat (timing VERIFIED) | whip | blur | cut | transition flash |
| S049 | 06:24.26–06:26.34 | 2.08 s | Action continues toward teal-ribbon close action (§4.4; #10 at 06:27 is S050) | fast pan | teal burst on black | cut | painted action |
| S050 | 06:26.34–06:28.31 | 1.96 s | Extreme teal/black painted abstraction — scarf/blade sweeping past camera (#10) | whip past foreground element | teal `#10B090` dominant | projectile/whip transition device | foreground wipe element |
| S051 | 06:28.31–06:29.35 | 1.04 s | Flash beat (timing VERIFIED) | whip | grey | cut | transition |
| S052 | 06:29.35–06:31.60 | 2.25 s | Three arrows/spears fly across pale sky (#11) | static/track with projectiles | pale `#D0D0D0` sky, black projectiles | arrows exit → cut to portrait | projectile wipe into next intro |
| S053 | 06:31.60–06:52.20 | 20.60 s | Nguyễn Xí intro: back view, teal scarf, sparks on arm (06:33) → portrait + brush calligraphy "Nguyễn Xí" + teal seal over blade (#12, 06:42) → full-body standing hero, teal scarf trailing (06:51) (VERIFIED compositions) | morph sequence with push/pull (exact path UNVERIFIED) | misty forest grey, teal accents | arrows-in morph; resolve to full body | long morphing-painting card sequence; type reveal mid-shot |
| S054 | 06:52.20–06:58.21 | 6.01 s | Hero on horse with dog pack in misty forest (#13: hound foreground left, teal cape rider) | slow pan right | pale mist, teal cape | cut | layered parallax painting (mist layers) |
| S055 | 06:58.21–07:04.21 | 6.01 s | Dog pack rests/alert in mist, hero seated with sword behind (#14) | slow push-in | white/grey mist | cut | static painting + subtle camera; possible ear/tail limited motion (UNVERIFIED) |
| S056 | 07:04.21–07:12.51 | 8.30 s | Thần Khuyển attack: hound on soldier's back (07:05) → mid-leap snarling hound vs Ming soldier with curved blade (#15, red blood wash) → red-tinted hound face burst (07:12) (VERIFIED compositions) | push-in on leap, then colour-flash out | grey forest → red wash at end | red flash transition out | frame-painted action peak; colour-wash transition |

### 6.3 Ending (S081–S104, 09:05–09:42) — grouped where cuts are sub-second

| Shot(s) | Start–End | Dur | On-screen action | Camera | Lighting / palette | Transition | Likely technique |
|---|---|---|---|---|---|---|---|
| S081–S084 | 09:05.29–09:11.43 | ~6 s total | Acceleration begins: short battle flashes (timing VERIFIED) | whips | grey/red/teal flashes | flash cuts | montage of painted stills/actions |
| S085–S093 | 09:11.43–09:16.97 | ~5.5 s, 0.08–1.58 s each | Sub-second flash montage (VERIFIED durations) | whip/blur | mixed | hard flash cuts | sting montage |
| S094 | 09:16.97–09:21.44 | 4.46 s | Black eagle + falling feathers on white wash (#16 at 09:20) | slow drift/pan (UNVERIFIED) | black on `#F0F0F0` | cut in; morph out | painted emblem shot; separator beat in montage |
| S095 | 09:21.44–09:25.11 | 3.67 s | Army ridge with teal flag (probe 09:24, VERIFIED) | pan | grey-green mass, teal flag | cut | wide battle painting |
| S096–S103 | 09:25.11–09:26.69 | ~1.6 s, 0.12–0.38 s each | Final flash burst into black (VERIFIED durations; probe 09:15 red wash is in this sting zone) | whips | red/black | flash → fade to black | sting montage |
| S104a | 09:26.69–~09:36 | ~9 s (visual phase; no scene cut detected) | Title card: *BÌNH NGÔ ĐẠI CHIẾN / COMING SOON 2020* (#17 at 09:34) | static (VERIFIED still) | black ground, silver + blood-red distressed type | fade in from black | static title element with texture; possible subtle scale (UNVERIFIED) |
| S104b | ~09:36–09:42.03 | ~6 s (visual phase) | Production card: *"MỘT SẢN PHẨM CỦA ĐUỐC MỒI"*, red *Việt Sử Kiêu Hùng* brush logo, sponsor marks (#18 at 09:39) | static | black ground, red logo | crossfade within S104 (UNVERIFIED exact mechanism; no >0.3 scene cut) | static end card |

Note (VERIFIED): the loudest audio window (09:00–09:30, §2) aligns with S081–S103 — picture and sound accelerate together into the title.

## 7. Free/local pipeline hypothesis for rebuilding this style (60 s *Tưởng Giới* teaser)

**Recommendation (UNVERIFIED hypothesis, reasoned from §4): HyperFrames (HTML/CSS/SVG/Canvas2D + GSAP) with procedurally painted layers — not papercraft.**

Why this stack matches the visual DNA better than papercraft (UNVERIFIED reasoning on VERIFIED visual facts):
1. **The source is flat paintings + camera, not folded objects.** The dominant moves are pan/zoom across large flat illustrations and morph dissolves between painted compositions (§6). Papercraft's charm is folded card depth, hinge motion and soft shadows — none of which appear here; adding them would fight the reference. HyperFrames/GSAP reproduces the actual grammar directly: one big SVG/Canvas painting per shot, animated `scale/translate` for Ken-Burns moves, layered mist/fore-ground planes for parallax.
2. **Monochrome + 2 accents is a shader/filter away.** Render everything in greyscale brushwork (Canvas2D procedural brush strokes, SVG feTurbulence displacement for bristle edges, splatter/speckle, paper-grain overlay), then tint only designated layers: blood-red `#701010` for enemy, teal `#10B090` for heroes. Papercraft would need physical colour separation per piece; here colour is a compositing decision — cheaper and more faithful.
3. **Ink-bleed morphs are native web effects.** Cross-dissolves with animated turbulence displacement / canvas mask erosion approximate the source's signature morph transitions (S002/S004/S042/S053) far better than hinged paper pieces sliding apart.
4. **Typography is part of the shot.** Brush-script name cards with seal stamps and the distressed title card are trivial in HTML/SVG (webfont + texture mask + SVG filter) and would be painful as paper cut-outs.
5. **Speed/iteration**: a 60 s teaser in the same grammar is mostly ~14–18 compositions, slow camera moves, and a 10–15 s finale sting — all scriptable, scrub-able and re-renderable locally with HyperFrames, matching this repo's free/local rule.

Concrete recipe mapped to the reference grammar (UNVERIFIED plan):
- **Paintings**: generate each shot as a large (≥2560 px wide) Canvas2D/SVG illustration: soft wash gradients (large radial/linear grey gradients + many low-alpha brush dabs), dry-brush edge strokes, splatter; keep silhouettes strong enough to read at 2.33:1. Reuse one hero portrait painting for push-in + morph-card beats like S042/S053.
- **Camera**: GSAP timelines — portrait push-ins (scale 1.0→1.15 over 6–14 s), pull-back reveals (S043 pattern), lateral pans on battle panoramas with 2–3 parallax layers (mist plane, mid troops, foreground spears), map pans with animated arrow paths (SVG stroke-dashoffset).
- **Transitions**: ink-bleed dissolve (crossfade + animated displacement/splatter mask), arrow projectile wipes, whip-blur pans (motion blur via SVG filter is expensive — pre-blur smeared duplicate layers instead), hard flash cuts only in the finale sting (0.2–0.5 s shots, reused compositions acceptable there — the reference itself reuses).
- **Action**: limited painted poses (2–4 poses per action) stepped at 8–12 fps inside the 24 fps timeline, with stretch/slide transforms and wash speed-trails; reserve fully smooth motion for camera and scarves/ribbons (teal ribbon = separately animated SVG path — the reference's most reusable device).
- **Colour discipline**: enforce the §4.2 palette as CSS variables; keep saturated pixels ≲3% outside finale/title. Teal = hero side, red = enemy/blood, always.
- **Type**: brush-script display font for name cards + small seal (coloured rounded rect with tiny text), distressed-metal treatment for the final title (SVG filter erosion over serif caps), silver line 1 / blood-red line 2.
- **Audio (free/local route)**: procedural Web Audio / Python synthesis — low drone + taiko-like drum pulses (sine burst + noise envelope) for the trailer wall, whooshes (filtered noise sweeps) synced to arrow/whip transitions, impact hits (pitched noise burst + sub thump) on sting cuts; narration recorded/mixed separately if VO is wanted (the reference is VO-led — budget for a voice performance, it carries the exposition). Target the reference's density (integrated ≈ −12 LUFS, near-continuous) but true-peak ≤ −1 dBTP to avoid the reference's 0.0 dBFS clipping (VERIFIED flaw, §2). Traditional-instrument colour, if desired, via synthesized plucked-string (Karplus-Strong) phrases — UNVERIFIED whether that would match; epic drums + drone is the safer match to the observed mix density.
- **Fallbacks**: if Canvas painting quality stalls, generate grey-wash illustrations as layered PNGs with Python/Pillow procedural brushwork (the same scripts already used for palette/contact here) and composite them in HyperFrames — same grammar, artwork source swapped.

Explicit non-goals / mismatches to avoid (UNVERIFIED judgements): folded-paper depth-of-field dioramas, bright multi-colour cast, cartoon squash-and-stretch, and per-character bone-rig (Spine-style) — the reference's figures mostly *are* paintings carried by camera/morphs; only the charge/dog beats read as true pose animation, and HyperFrames stepped poses cover those.

## 8. Methods & scratch files (all inside `_mb/binh-ngo/`)
- `download.py` — yt-dlp info JSON + vi subtitles + 1080p-capped MP4 download.
- `make_post.py` — info JSON → `source/binh-ngo/post.md`.
- `analyze_media.py` — ffprobe, ebur128 loudness, silencedetect, scene detection (`gt(scene,0.3)`) → `analysis.json`.
- `subs_timeline.py` — subtitle cue timeline used for act structure.
- `probe_frames.py` / `probe_contact.py`, `probe2.py` / `probe2_contact.py` — whole-film and candidate-window frame probes (looked at, §4–§6).
- `motion_probe.py` — start/mid/end frames of long shots (camera/morph evidence, §6).
- `extract_curated.py` — final 18 keyframes → `teardown/binh-ngo/frames/` (timestamps in `picked.json`).
- `make_contact.py` — labelled contact sheet (generator of `contact.jpg`).
- `palette.py`, `palette_accents.py` — dominant hex + accent clusters (§4.2).
- `audio_windows.py` — per-30 s loudness windows (§2).
- `extract_final.py` is an earlier unused draft of the frame picker (superseded by `extract_curated.py`).
