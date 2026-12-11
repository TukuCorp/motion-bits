# Tưởng Giới v11: master workflow (90 s painterly teaser)

Master run book. It replaces `plans/2026-12-10-tg-v8-workflow.md` and `plans/2026-12-11-tg-v10-workflow.md` as the document to follow; they stay as evidence. Rules marked **[v8]** were proven in the v8 run; **[v10]** came from the v10 pilot; **[v11]** are new and still need the pilot to prove them.

User decisions (2026-12-11): 90 s, 14 beats (13 shot + verse card), 13 Veo Lite takes, the extra 30 s over v8 only for action (Sơn – Thủy first), **150 cr cap** (raised to 200 by user 2026-12-12); **20 cr mini-pilot** (b07 Thạch Sanh + b11 Sơn – Thủy) before the full run; music = trailer score + SFX layer **+ a hát ru lullaby line from bà**. Claude ≤ **10 % weekly** for the whole task; agy writes **only** the subtitles, poem and lullaby lyrics; every other job runs on necro Ember lanes (`opencode-go/muse-ember-1.1-free`).

## 0. Why v10 fell short, and what v9 did right (pilot strips viewed 2026-12-11)
| | v9 pilot (good, `youtu.be/K5fi2JjBsgo`) | v10 pilot (weaker, `youtu.be/nsmIhdLETfc`) | v11 rule |
|---|---|---|---|
| Held beat | one integrated NB3 painting, Linh lit by the same torch, slow push + name tag | composited RGBA layers: turtles too big, Linh flat and brighter than the plate, fog over her face, nothing moves | **R1** no layer-composited character tableaux; held beats = one integrated painting |
| Linh | mid-ground, 3/4 view, ~40 % frame height, *causes* the event (raises the shell, the ship explodes) | b06: crouched, passive ("stays crouched in the start pose"); b11: tiny back-view dot dead centre | **R2** Linh drives or answers every action beat |
| Opponents | ships, fleet, fire carry the motion | gods stand like statues; the boulder bursts in the wrong place | **R3** every body in frame gets a verb chain |
| End frame | a real change of state (calm sea → burning wreck) | b11 end ≈ start (changed 0.096), so Veo flashes the lightning and drifts back to the start pose | **R4** end frame = aftermath, changed ≥ 0.15 |
| Veo prompt | timed actions | one sentence per beat (`beats-v10.json`); the v10 two-block / three-phase rules were adopted in the plan but never written into the beats | **R5** the beats file carries the full LOCK + timed MOTION prompt; a lint script refuses one-liners |

## 1. Action-scene recipe [v11] (from the transcripts in `source/`)
- **R1 Integrated paintings.** A held beat is one NB3 painting with Linh painted in, under the scene's own light, plus a 3-6 % push (v9 b01). FX overlays (embers, rain, fog) only at ≤ 35 % opacity and never over a face. (v10 pilot b04; lessons.md "Character cutouts").
- **R2 Staging.** Linh on a thirds line, 30-50 % of frame height in action beats (≥ 15 % even in epic wides, never back-view only), 3/4 view toward the action, face readable in ≥ 10/14 beats. In each action beat she *does* one thing: raises the shell, swings the lantern, braces, shouts. Each beat names an `action_verb` for her.
- **R3 Every body moves.** Gods, creatures, robbers get a wind-up, strike and recoil. Weight reads through shifts: "the front drops as the weight shifts forward" (QQ [28:32]); "how this body carries its weight" (HIG [19:21]).
- **R4 Aftermath end frames.** The end frame shows the result (wreck burning, wave broken, cage open), `pose_check` changed in [0.15, 0.35], background SSIM ≥ 0.80. Near-copy end frames make Veo play the action and then return to the start.
- **R5 Three-phase timed MOTION.** `LOCK:` STYLE_LOCK verbatim (lock style first, then the motion: JOY [13:03]). `MOTION:` 0-2 s anticipation (embers gather, water pulls back, arm draws back: HIG [20:49]), 2-4 s impact (one focal hit, screen direction named), 4-8 s follow-through (debris arcs and falls, smoke rolls, Linh reacts). Real physics words, uneven rhythm (JOY [12:35]); no "smoothly", "dynamic", "epic".
- **R6 Only what the shot can show.** Don't describe small details in a wide shot: Veo pushes in uninvited to show them (JOY [10:40]). Wides get silhouette + path + tempo only.
- **R7 Action → reaction.** The payoff is the reaction (QQ [24:36]): pair the biggest impact with Linh's reaction shot. **b11 = 5 s wide clash + 3 s Linh close-up insert (b11r)**, cut on a downbeat. Close-up gives the pause, then cut back wide (QQ [34:55]).
- **R8 Order of events, stated step by step** (QQ [24:47]): "first … then … only after …" inside MOTION, and the order is checked before spending.
- **R9 Chain touching Veo beats** (ZAK [08:31]): start of beat N = last frame of take N-1, NB3-cleaned (b10→b11, b12→b13).
- **R10 Fix it in the still** (JOY [08:52]): colour, light direction and every defect are fixed in the NB3 frame, never by rewriting MOTION. Max 2 paid takes per beat [v8]; if a beat fails twice, simplify the action, not the prompt (QQ [20:47]: plan the action when you expect many retries).
- **R11 Segment logging** [v10]: 3 fps strip per take; note the usable range; the edit uses the best 2-6 s, cuts denser in Act 3 (teardown: a cut every 1-3 s in the climax).


## 1b. Reference teardown rules [v11] (`teardown/quang-trung/shots.md`, 63 shots, 2026-12-11)
- **T1a Scale split (user 2026-12-11):** humanoid gods (Sơn Tinh, Thủy Tinh, Thạch Sanh, Cuội...) are human-sized, at most about 1.3× a man. Beasts and monsters (Chằn Tinh, thuồng luồng, Kim Quy, đại bàng, Thủy Tinh's water creatures) can be as big as the shot needs for impact. They still have real animal anatomy (no armour, no glowing cores, no riders), and painterly light keeps them in the film's style.
- **T1 Scale law:** nobody is colossal. Heroes are about 7-7.5 heads tall. Power comes from framing (low angle S026), light (rim and lightning S025), a costume silhouette mass (fur collar or cape catching rim light, S005/S015) and environment: armies, terraces, fleets, storm (S023-S029). For us: Sơn Tinh and Thủy Tinh follow `v11/design/son-thuy-bible.md` (Văn Lang dress, story-true) **rendered** the teardown way. Where the teardown suggests helmets or capes (rule 3), the bible wins on costume; the teardown wins on proportion, light and staging.
- **T2 Palette discipline:** ink-grey paper base, colour only as thin washes on key subjects, jade reserved for Linh's shell (S037).
- **T3 Moving layers on held bodies:** cloth, ribbons, banners, fog and hair move every frame while bodies hold or make one gesture (S021 sword arm, S026 ribbons, S042 pointing arm). In Veo MOTION blocks: one body gesture per god per shot, continuous cloth/hair/rain/fog motion.
- **T4 Battle cut rhythm:** anticipation hold → impact close (fireball white → pink → orange, foreground debris in slow motion, S041/S044) → reaction insert ≤ 1 s → aftermath hold ≥ 5 s (S056-S058); 1.5-2 s per shot in the impact chain. Applies to b11/b11r editing and to the use_range choices.
- **T5 Name tag:** vertical white brush calligraphy on a black ink blot beside the head, fades in over 0.5-1 s, first appearance only (S005, S007).
- **T0 Ignored on purpose:** teardown rule 2 (separate figure layers sliding in) conflicts with R1. v10 failed with composited layers, so frames stay integrated paintings; only FX and name tags go on layers (N6).
- **T6 Sound shape:** dialogue sections around −14 to −20 dBFS RMS with swells only on decision gestures; battle wall −8 to −12 dBFS with a jump of about +8 dB at the first explosion cut (S037); then decay into the verse card (S059).

## 2. Trailer music recipe [v11] (HBO video, `source/rtTasuhY1qg-transcript/`)
- **M1 Grid first** [01:36]: measure the score's BPM (target 80 BPM, 4/4); write every beat and downbeat into `v11/audio/grid.json`. Cuts snap to the nearest beat (≤ ±0.375 s); act turns (b02 fall, b07 Act 3, b11 clash, b12 drop) land on downbeats. The edit follows the music, not the other way round.
- **M2 Five SFX** [03:05]: hit (accent), suckback (pull into a hit), whoosh (fast transition), riser (long build b09→b11), under-drone (mood bed). Cue sheet in `beats-v11.json` (`sfx` per beat). Thunder and impacts sit on beats [06:13].
- **M3 Tone turn** [05:41]: b01 lullaby clean → b02 broken ritual: reverb + drone + low boom; Act 3 stomps/claps/horn hits layered on [07:04-08:34].
- **M4 Stem treatment** [12:01]: Act 3 lullaby muffled like a far radio (highpass ~300 Hz, lowpass ~3 kHz, reverb) under the war, drowned by drones [14:00].
- **M5 Music stops, sound continues** [08:05]: at b12 (Kim Quy's eye opens) the score cuts out on a suckback, impact SFX carry it; b13 the lullaby returns clear and alone under the verse card.
- **M6 Vocal over instrumental** [17:35]: make the lullaby and the instrumental as **separate Flow Music tracks at the same BPM and key**, align on the grid, add light reverb to the voice. UNVERIFIED: whether Flow Music sings given Vietnamese lyrics; fallback 1 = a hummed "À ơi" vowel line; fallback 2 = local stem split of a vocal track (only if Demucs is already installed; no new paid tools).
- Loudness and mux as v8: −14 LUFS, TP ≤ −2.5 dBTP pre-AAC [v8]. SFX from Freesound CC0 first, CC BY with exact attribution [v8]; Veo's own take audio is a candidate impact source [v10].

## 3. Look and identity (unchanged from v10, proven) [v10]
STYLE_LOCK, verbatim at the top of every NB3 and Veo prompt: "Vietnamese thủy mặc ink-wash painting on warm rice paper, expressive dry-brush strokes and ink splatter, grey ink tones with thin muted colour washes on key subjects only (ochre earth, teal-black water, jade #2fbfa5 light), misty atmospheric depth, big simple readable shapes, no text, no letters, no watermark."
Look B chosen 2026-12-11; style anchor image 1 = V/pilot/lanes/v11epic/b11_start_B.png
Linh canon = `linh_sheet.png` attached to every start frame (face/hair/clothes only). Jade token `#2fbfa5` arc as v8. Name tags as calligraphic overlays (0 cr). One master painting per location, inserts cropped from it.


## 3b. Nano Banana 3 recipe [v11, from the Google docs 2026-12-11 + the b11 failure]
Source: https://docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3 and its best-practices page. Our frames looked generic because we used NB3 as a one-shot text-to-image tool: one long prompt, one reference (linh_sheet), no style anchor. So it fell back to its default fantasy-game look.
- **N1 Reference pack, named roles:** NB3 takes up to 14 reference images and binds them by order ("the man from image 2 stands on the ridge from image 4"). Each frame attaches: image 1 = style anchor (b11_start_B.png, `V/pilot/lanes/v11epic/b11_start_B.png` / `V/design/style_anchor_B.png`, style only, never teardown frames), image 2-3 = character sheets of everyone in the shot, image 4 = location master. The prompt names each image's role. Probe how many images Flow's image prompt accepts and record it in FLOW-CAPS.md.
- **N2 Character sheets first:** every named character (Sơn Tinh, Thủy Tinh, Thạch Sanh, Chằn Tinh, Cụ Rùa, Chú Cuội, Kim Quy) gets an approved turnaround sheet (front, 3/4, profile, face close-up, neutral background) built from `v11/design/*-bible.md` before any scene frame. Claude or the user approves each sheet.
- **N3 Prompt order:** camera and lens, then light, then back → mid → foreground, then the action. Describe positively, give hex colours, and drop "no X" lists except the STYLE_LOCK's last clause.
- **N4 Edit in short turns:** fix defects with short follow-up edits in the same chat ("lower the boulder so it is fully in frame; keep everything else"), with keep-clauses, not by regenerating. Use region or mask edits for local fixes. Start/end pairs: generate the end frame as a follow-up edit of the start frame in the same chat.
- **N5 Resolution:** draft at 1K/2K, then upscale the approved frame to 4K in Flow (free on Pro), then downscale to 1920×1080 for Veo.
- **N6 Layers only where they help:** RGBA layers and layer split are for FX overlays (embers, rain, fog) and name tags, not for building character scenes (R1).

## 4. Beat map (90.0 s, 13 Veo Lite takes = 130 cr + 20 reserve)
**User rule (2026-12-11, second message):** the 30 s added over v8 goes only to the action scenes, and Sơn Tinh – Thủy Tinh comes first in animation, visuals and time. So every non-action beat keeps its v8 length (50 s total), Thạch Sanh grows 5 → 14 s (2 takes) and Sơn – Thủy 5 → 26 s (4 takes). The v10 bridge "Rơi xuống hồ" is dropped (v8 went straight from b02 to Tộc Rùa), and Cây Đa + Kim Quy is one 8 s beat again, as in v8.
**Sơn – Thủy priority:** its NB3 frames go first in the keyframe lane, with one master valley painting and up to 3 NB3 tries per frame (others 2); the 20 cr reserve goes to Sơn – Thủy retakes first, then Thạch Sanh, then the rest; its edit gets the densest cuts (action → reaction).

| beat | s | title | route | Linh action (R2) | music (M1-M5) |
|---|---:|---|---|---|---|
| b01 | 6 | Lời hứa trong màn | Veo (performance) | 5-yr-old Linh; bà closes her hand over the beads | lullaby clean, drone low |
| b02 | 7 | Đêm giỗ vỡ lễ | Veo | reaches for the toppling incense bowl; the beads pull her into the dark | reverb + boom on downbeat, suckback at the end |
| b03 | 7 | Tộc Rùa xứ Thanh Giang | Veo | in the shallows, receives the shell as Cụ Rùa rises | hit on arrival, drone, low horn |
| b04 | 4 | Thác vàng mã Tam Giới | Veo | rides the paper-money fall, shell lit | whoosh in |
| b05 | 5 | Phục kích Mỏ Kim Tiền | Veo | swings the shell's light; chain whips, cart blasts | stomps, hit |
| b06 | 6 | Đèn lồng Chú Cuội | Veo | lifts the lantern; it flares and lights the path | claps, lullaby muffled |
| b07 | 8 | Thạch Sanh: nhát rìu | Veo **pilot** | braces behind Thạch Sanh as the axe meets Chằn Tinh's fire | Act 3 downbeat, horn hit on strike |
| b08 | 6 | Thạch Sanh: Chằn Tinh gục | Veo | runs through the collapsing cave mouth, shell lighting the way | boom, whoosh out |
| b09 | 6 | Sơn Tinh dựng núi | Veo | thrown off balance as the ground lifts, looks up | riser starts, thunder on beats |
| b10 | 8 | Thủy Tinh dâng sóng (start = b09 last frame) | Veo | shields her face from the spray | riser, thunder on beats |
| b11 | 8 | Sơn Tinh – Thủy Tinh đại chiến (start = b10 last frame) | Veo **pilot** (wide) | ≥ 15 % height, third line, shell raised | suckback → biggest hit |
| b11r | 4 | Linh phản ứng (insert) | Veo | close-up 3/4: hair whipped, shell flares | hit tail |
| b12 | 8 | Mở ấn Cây Đa + Thần Kim Quy thức tỉnh | Veo | presses the shell to the seal; the eye opens | drone up; **music cuts at the eye**, SFX carry |
| b13 | 7 | Thẻ thơ + 想界 | verse card (0 cr) | tiny silhouette, lower edge | lullaby alone, clear |

The pilot moves from b06 + b11 to the two action scenes, **b07 Thạch Sanh + b11 Sơn – Thủy** (still 20 cr).

## 5. Pipeline, owners, gates
| # | Stage | Lane (Ember unless noted) | Output | Gate (who) | cr |
|---|---|---|---|---|---|
| 1 | Beats + story | `v11story` | `v11/beats-v11.json`, `STORY.md`, `tools/lint_beats.py` | lint passes: 14 beats, 90.0 s, R2/R4/R5 fields present (Claude reads lint output + 2 beats) | 0 |
| 2 | SVG boards | `v11sk1` b01-b07, `v11sk2` b08-b14 | `v11/sketches/*.svg` with Linh at her thirds position, action arrows, timing ticks | XML + palette check; Claude views the page once | 0 |
| 3 | Storyboard page | `v11page` | `v11/index.html` (v10 `build_page.py` pattern + action/music columns), shot.py PNGs | **USER approves storyboard** | 0 |
| 4 | Pilot keyframes | `v11pnb3` (`/u/1`, NB3) | b07 + b11 start/end pairs (R2/R4), sheet.png | pose_check changed ≥ 0.15; Claude views sheet | 0 |
| 5 | Pilot takes | `v11pveo` (`/u/0` first) | b07, b11 takes + 3 fps strips | ≤ 20 cr; Claude views strips | 20 |
| 6 | Pilot cut + upload | `v11pasm` → `v11ytpilot` | pilot mp4 (silent), Unlisted URL | **USER approves recipe** | 0 |
| 7 | All keyframes | `v11nb3a` b09-b11r first (Sơn – Thủy), `v11nb3b` the rest (serial: one Helium tab) | pairs + b09 painting + b11r | pose_check; contact sheet | 0 |
| 8 | All takes | `v11veo` | 11 remaining takes, `CREDITS.md` | running total ≤ 150; strips | ≤ 130 |
| 9 | Lyrics + verse | **agy** `v11poem` | lục bát subtitles (14 beats) + 2-4 line lullaby (À ơi), prosody-checked | user picks if options given | 0 |
| 10 | Music + SFX | `v11music` (Flow Music, user signed in) | instrumental 80 BPM + lullaby vocal, `grid.json`, SFX pack with licences | BPM measured; Claude listens to nothing, reads LUFS + cue table | 0 |
| 11 | Assembly + mix | `v11asm` | silent 90 s on grid → mixed → subs burned; 1080p + 1440p masters; QA json | ffprobe 90.0 s, 0 black/freeze, −14 LUFS; Claude views final strip | 0 |
| 12 | Upload | `v11yt` | Unlisted review copy; Public = user uploads 1440p [v8] | **USER** | 0 |

Hard rules kept [v8]: one Helium tab at a time across all lanes; Work `/u/0` drained before Personal `/u/1`; read the live quote and check `running_spent + 10 ≤ cap` before each plain Approve, never "Always approve"; frames-only Veo (no `@Linh` with start+end); NB3 2K → 1920×1080 Lanczos4, `cv2.imdecode` for Vietnamese paths; ≤ 2 renders on the CPU at once; never sign in for the user; public credits file as v8. Flow facts [v10 FLOW-CAPS]: only Veo 3.1 Lite (10 cr/8 s 720p) and Omni 1.2 Flash (24 cr 720p) are offered; Fast/Quality are not; the 1080p upsampler is free for 8 s clips (try it on the final takes).

## 6. Necro Ember plan
- **Launch:** `hc run --bg --name <lane> … launch_opencode.py --model opencode-go/muse-ember-1.1-free --prompt "Read the brief … report-back"` from t1m0; brief files in `productions/tuong-gioi-storyboard/v11/briefs/`. Plain mode for all lanes; goal mode only for `v11asm`.
- **Parallel only off-browser:** stages 1-3, 9-11 can overlap; browser lanes (4, 5, 7, 8, 10, 12) run strictly one after another.
- **Reuse drivers, don't rewrite:** NB3 = `v10/pilot/lanes/v10pnb3/{nb3_drive.js,run_nb3.py,post.py}`; Veo = `v10/pilot/lanes/v10pveo2/{flow_v10_drive.js,lane.py}`; assembly = `v10/pilot/assemble_pilot.py` + v8 `prod/tools` and `final/mux_final.py`; subs = v8 `prod/subs/build_subs.py`.
- **Report contract:** each lane's NOTES.md starts with ≤ 10 summary lines (outcome, credits before/after, files, defects). Claude reads only that block, the lint/QA output and one contact image. If a lane goes idle without `hc send`, check its output paths first [v8].
- **Stall limit** 45 min per lane; one `continue:` nudge, then a fix round, then relaunch on the same brief.

## 7. Claude quota budget (≤ 10 % weekly; 39 % left at start, weekly reset 2026-12-14 01:00 UTC)
| phase | budget |
|---|---|
| Plan + story lane launch (this session) | 2.5 % |
| Storyboard verify + page publish | 1.0 % |
| Pilot briefs, verify, upload | 1.5 % |
| Full shoot verify | 2.0 % |
| Music, subs, mix, final QA | 2.0 % |
| Reserve | 1.0 % |
Check `quota-axi` at each USER gate and log it in activeContext.md. **Stop line: 29 % left.** If a phase overruns, hand the next phase's verification to an Ember verify lane and keep only the gate decisions with Claude.

## 8. Open items
- Flow Music vocal with Vietnamese lyrics: probe in `v11music` first (M6 fallbacks).
- agy quota for `v11poem`: one session; if agy is capped, the user decides whether Claude writes the verse (counts against the 10 %).
- Weekly reset 2026-12-14: if stages 7-8 hit the Claude stop line, wait for the reset before the final mix.
