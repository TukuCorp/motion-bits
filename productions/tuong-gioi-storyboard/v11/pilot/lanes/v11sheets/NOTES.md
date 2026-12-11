Outcome: 2 god sheets in v11/design/ + new b11 pair in v11/pilot/frames/ (1920x1080), serpent rule applied; old golem pair preserved as b11_start_golem.png / b11_end_golem.png in this lane; sheet.png shows all six, labelled, and was opened.
Balance before = after = 940 (Personal Pro /u/1) — 0 credits spent; every generation's agent reply stated Free / 0 credits.
NB3 generations: 10 / 18 cap (sheet_son_tinh 1, sheet_thuy_tinh 1, b11_start 3 incl. Linh-size fix + serpent edit, b11_end 5 incl. aftermath fixes + serpent derivation); run_log.jsonl all outcome=ok, no Reject clicks needed.
Flow accepts 12 images in one image prompt, in attach order (probe, no generation) — see v11/pilot/FLOW-CAPS-NB3.md.
pose_check OK: changed=0.221 (in [0.15, 0.35]), ssim_bg=0.976.
Negative-list check (bible §5.3, item by item below): ALL PASS, with the 2026-12-11 user rule applied — giant thuong luong serpent beside Thuy Tinh is a beast, not a mount (no rider, no saddle, no armour on the god).
4K upscale: download menu offers "4K Upscaled" tagged "Upgrade"; activation attempts returned the 2K original asset only (2720x1530), so finals stay on the 2K → 1920x1080 Lanczos4 pipeline. No credit dialog appeared.
Defects: gods read ~38-42% of frame height vs the 28-34% staging band (human anatomy, scale from elevation — see measurements); Linh's face is profile/back-3/4, not front-readable; her end-frame screen-right travel is small in x (advance reads via stride + foreground spine); serpent coils exit the right edge into the flood.

# v11sheets notes — Son Tinh + Thuy Tinh sheets, then b11 frames with reference pack (NB3, 0 cr)

Date: 2026-12-11. Brief: `productions/tuong-gioi-storyboard/v11/briefs/v11sheets.md`. Read first: `plans/2026-12-11-tg-v11-workflow.md` §3 (STYLE_LOCK) + §3b (NB3 recipe N1–N6), `v11/design/son-thuy-bible.md` §4–§5 (designs, 5.1 character lines, 5.2 b11 staging, 5.3 negative list) plus the user-rule note inserted at the top of §5 during this run (gods human-sized; beasts may be huge — giant thuong luong beside Thuy Tinh, no rider/saddle/armour), and `v11/beats-v11.json` b11 (Linh staging + `start_frame_prompt_en`). Driver copied from `v11/pilot/lanes/v11pnb3/` into this lane and extended: multi-image attach in order (already in the copied driver, verified live with 4 inputs), plus new steps `probe_attach`, `followup` (same-chat edit, reopening the project URL), latest-tile download (`tileIndex=-1`), `editor_info` / `download_menu_info` / `download_4k`. Style anchors copied to `C:/Users/tukum/AppData/Local/Temp/` before attaching (`b10_end.png`, `b05_start.png`, `linh_sheet.png`, then the two new sheets as `sheet_son_tinh.png` / `sheet_thuy_tinh.png`). No teardown/`source/` image was attached. One Helium tab at a time (phase wrapper opens one tab per phase, closes it in a `finally`); tabs list empty at the end. Never signed in or switched accounts.

## Credits and call count

- Account: Personal Pro `/u/1/` (<personal-account>, PRO). Balance read before the probe and again after all generations: **940 → 940** (`balance_log.jsonl`). Every NB3 reply stated Free / 0 credits (`freeSeen=true` in `run_log.jsonl` for all 10); no Approve/Reject radios ever appeared and no positive quote was ever shown; the driver would have clicked Reject on any positive cost.
- **NB3 generations: 10 / 18** (all `outcome=ok`): `sheet_son_tinh` ×1, `sheet_thuy_tinh` ×1, `b11_start` ×3 (initial 4-reference generation, Linh-size follow-up fix, serpent follow-up edit of the second chat tile), `b11_end` ×5 (same-chat aftermath follow-up, amplification fix, Linh-move fix, serpent aftermath derivation from the new start, tall-wall fix). Sheets used 1 try each (cap was 3 each). Superseded attempts kept in this lane (`b11_start_v1..v3`, `b11_end_v1..v5`, `*_golem` originals). The probe and the 4K-download attempts submitted no generation and are not counted above; if the 4K attempts were counted as calls the total would still be ≤ 18.

## Probe (goal 1)

No generation: in a fresh `/u/1` project, 12 distinct PNGs were uploaded in one batch and attached one by one; the ingredient count rose 1→12 with no refusal or maximum message, chips in attach order (all labelled only "Ingredient" in the a11y snapshot, so prompts must name roles by position — image 1…image N). Reopening that project in a new tab cleared the prompt ingredients (extension probe13–16 attached onto an empty prompt), so >12 simultaneous was not cumulatively tested; verified acceptance is 12. Full record: `v11/pilot/FLOW-CAPS-NB3.md`, evidence `probe_result.json` / `probe_more_result.json` in this lane.

## Sheets (goal 2)

Attached image 1 = `b10_end.png` with the brief's wording ("image 1 is the painting style to match: brush texture, light and palette only, not its content"); STYLE_LOCK + bible §5.1 character line + §5.3 negative list in each prompt (`prompt_sheet_son.txt`, `prompt_sheet_thuy.txt`).

- **`v11/design/sheet_son_tinh.png`** (try 1, accepted): same man in front / three-quarter / profile / face close-up on plain dark neutral background, full body head-to-toe in the three standing views. Black topknot with two worn feathers, short beard, stern face, faded earth-ochre tunic over dark wrapped cloth/trousers, bronze belt buckle and armlets, spiral forearm tattoo, stone-dust/moss flecks on hems, plain unglowing dark-wood staff and small closed wrapped book at the belt. Minor deviation: he holds the staff in all three standing views (prompt asked front view only) — kept, as it reads as one consistent identity reference. Human anatomy throughout; no golem/armour/horns/glow/text (Flow sparkle bottom-right, allowed precedent).
- **`v11/design/sheet_thuy_tinh.png`** (try 1, accepted): same lean man in front / three-quarter / profile-shouting-with-raised-empty-hand / face close-up, plain dark neutral background, full body in the standing views. Long loose rain-soaked black hair, wet stern face, wave-spiral tattoos on forearms and neck/chest, deep teal-black soaked short tunic over wrapped cloth, one bronze armlet, riverweed strands at the sash, bare feet in foam. No weapon, no armour (no scale/plate/lamellar), no horns/crown/helmet, no jade `#2fbfa5` on him. Flow sparkle bottom-right.

## b11 pair (goals 3–5)

- **Start** (`prompt_b11_start.txt`, N3 order: camera/lens → light → back/mid/foreground → action): attached in order image 1 `b10_end.png` (style), image 2 `sheet_son_tinh.png`, image 3 `sheet_thuy_tinh.png`, image 4 `linh_sheet.png`, each named in the prompt; ingredientCount=4 confirmed. Built from the bible §5.2 b11 staging line + beats b11 Linh staging, with both §5.1 character lines and the §5.3 negative list condensed into the prompt. v1 → v3 chain in project `0004a008-c1cb-4870-afc1-5d3ef6b119c7`: v1 Linh was ~42% of frame height in profile (oversized vs 18% staging); a short same-chat follow-up fix shrank her to ~21% on the left ledge (v2 = `b11_start_v2.png`); a second same-chat follow-up edit of that second chat tile added the giant thuong luong per the user rule (v3, final). Final start: human Son Tinh screen-left on the rising cliff (topknot/feathers, ochre tunic, staff planted, free arm raised, book at belt; rock slabs + dust + tiny villagers with bamboo fence behind), human Thuy Tinh screen-right on the wave crest with empty hands raised, GIANT real serpent beside/behind him (wet-scaled long neck arching over the crest, smooth head with fin crest, open mouth in spray, coils sinking into the flood at the right edge — several times Thuy Tinh's height, no rider/saddle, nothing on its back, no legs/claws), low rock wall just shouldering up centre-frame, flooded fields/rooftops far below, rain wall + forked lightning, Linh small at the left third on the rock ledge with the jade shell raised overhead in both hands.
- **End**: derived as a short follow-up edit in the SAME chat from the final start tile (keep-clause for camera, gods' identity, serpent identity and layout), amplified to a clear aftermath — tall jagged rock wall centre-frame splitting the wave in white spray at its base, large debris fan/arc falling top-centre, both gods recoiling (Son staff planted arm lowered; Thuy hands lowered a step back), serpent recoiling with huge head thrown back mouth open, Linh advanced down the cracked rock spine into the left foreground mid-stride, shell raised overhead streaming jade light. (An earlier non-serpent end derivation reached changed=0.236, then was superseded when the serpent rule arrived; the shipped end is the serpent derivation + tall-wall fix, tiles 6→7 of the same project chat. Superseded ends kept as `b11_end_v1..v4`.)
- **4K upscale (goal 5)**: the editor download menu offers `2K Original size`, `4K Upscaled`, `8K Upscaled`; the 4K/8K items carry an "Upgrade" tag and no credit quote is displayed. Activation attempts (role-menuitem, force-click, snapshot ref, synthetic events, keyboard ArrowDown+Enter) on the final end tile (`upscale_result_b11_end.json`) all resulted in the 2K Original download (same asset hash `…3ad41533.png`, 2720x1530) — no 4K file was obtained and no charge/dialog appeared. Per the brief's condition ("if the editor offers it at 0 cr") there is no verified 0-cr 4K path on this Pro account, so both finals remain 2K downloads resized to 1920x1080 with Lanczos4 (driver pipeline). No defect-fix generations were needed beyond the follow-up edits above (no cropped boulder — there is no boulder; wave/serpent-coil crop at the right edge is the beast exiting into the flood, head fully in frame; no extra limbs or text observed in finals).

## pose_check (gate, exact output)

`python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py productions/tuong-gioi-storyboard/v11/pilot/frames/b11_start.png productions/tuong-gioi-storyboard/v11/pilot/frames/b11_end.png`

```
OK productions/tuong-gioi-storyboard/v11/pilot/frames/b11_end.png: ssim_bg=0.976 changed=0.221
```

Tool OK and changed in [0.15, 0.35]. (Superseded attempt noted: first serpent-end derivation measured changed=0.167 — in range but with a low wall; the tall-wall fix raised it to 0.221.)

## Staging measurements (grid aids measure_b11_start.png / measure_b11_end.png, lane only)

| figure | staging | measured (start) | measured (end) |
|---|---|---|---|
| Linh | left third, ~18%, 3/4, shell raised | ~21% of frame height (head ~41% down, shoes ~62%), centre x ~15%, profile/3-4-back facing clash, shell overhead | ~29% (foreground spine, head ~58%, shoes ~87%), centre x ~16%, mid-stride shell overhead — x-travel small, advance reads via stride + lower foreground position |
| Son Tinh | ~28–34% frame height, human | ~38% (head ~17%, feet ~55%) | ~34% recoil (head ~18%, feet ~52%) |
| Thuy Tinh | ~28–34% frame height, human | ~42% (head ~37%, feet ~79%) on wave crest | ~42% recoil, hands lowered |
| Serpent | (user rule) giant beast beside Thuy | head top ~7% down, mouth/neck arching over crest, coils exit right edge | head thrown back top-right, fully in frame |
| Rock wall | rises centre-frame | low, just shouldering up centre-bottom | tall jagged wall centre (top ~45% down) splitting wave in spray |

Gods' above-band frame heights come from elevation/foreground staging, not enlarged anatomy — bodies are ordinary human men as on the sheets (compare the tiny villagers on Son's crest and Linh beside him).

## Negative list check (bible §5.3, item by item — sheets + b11 pair)

1. No golem — **PASS** (living human men of skin and cloth in all four deliverables).
2. No stone body — **PASS**.
3. No lava body — **PASS**.
4. No glowing chest core — **PASS** (no core/glow on either god).
5. No glowing cracks, eyes or runes on skin or cloth — **PASS** (tattoos are plain dark; the only glow is Linh's jade shell, which is hers alone).
6. No oversized muscles / enlarged anatomy — **PASS** anatomy-wise (ordinary ~7-head human proportions as on the sheets; frame-height % is elevation staging, noted above).
7. No sci-fi armour — **PASS**.
8. No fantasy-game plate armour — **PASS**.
9. No scale armour — **PASS** on Thuy Tinh (soaked cloth tunic; the serpent's wet scales are beast anatomy under the user rule, not armour worn by the god).
10. No lamellar armour — **PASS**.
11. No dragon-rider knight — **PASS** (Thuy Tinh stands beside the serpent on the crest, hands empty, clearly separate).
12. No dragon mount with legs, claws or saddle — **PASS** under the user rule (the thuong luong is a free beast rising from the flood beside him: no rider, no saddle, nothing on its back, no legs/claws shown; coils in the water). This overrides the bible's earlier foam-only treatment, per the §5-top note.
13. No horns — **PASS** for both gods (no horns, crown or helmet anywhere on them; the serpent's neck crest is a wet fin, not horns/antlers).
14. No horned helmet — **PASS**.
15. No crown — **PASS**.
16. No European sword / Western fantasy costume — **PASS** (plain wooden staff for Son; Thuy weaponless).
17. No temple mandarin robe or mũ as battle dress — **PASS** (short Đông Sơn-style tunics over wrapped cloth; no mũ).
18. No bare loincloth-only primitive — **PASS** (full tunics with wrapped lower cloth/trousers on both gods).
19. No trident — **PASS**.
20. No glowing staff, orb or book — **PASS** (staff plain dark wood, unglowing; Son's book small, closed, wrapped at the belt).
21. No 3D render look — **PASS** (painterly oil-brush matte painting matching the b10 anchor).
22. No text, letters or watermark — **PASS** (no text in any deliverable; only the allowed Flow sparkle bottom-right on the end frame and sheets).

## Deliverables and writes

- `v11/design/sheet_son_tinh.png`, `v11/design/sheet_thuy_tinh.png` (1920x1080) — the only writes to `v11/design/`.
- `v11/pilot/frames/b11_start.png`, `v11/pilot/frames/b11_end.png` (1920x1080) — supersede the old pair; old pair preserved in this lane as `b11_start_golem.png` / `b11_end_golem.png` (copied before any overwrite).
- `v11/pilot/lanes/v11sheets/sheet.png` (1920x792): sheets, old golem pair and new serpent pair side by side, labelled — opened and inspected. Lane also holds the copied/extended driver (`nb3_drive.js`, `run_nb3.py`, `phase.py`, `balance` via phase), `setup_lane.py`, prompt files (sheets, start, start fix, start serpent, end follow-up, end fixes, end serpent, end serpent fix), `run_log.jsonl` (10 ok generations), `balance_log.jsonl`, `probe_result.json`, `probe_more_result.json`, `editor_info_result.json`, `download_menu_result.json`, `upscale_result_b11_end.json`, `measure_b11_start.png`, `measure_b11_end.png`, `post.py`, superseded attempts (`b11_start_v1..v3`, `b11_end_v1..v5`), `check_js.py`, `make_probe_more.py`, this NOTES.md, and `__pycache__/`.
- `v11/pilot/FLOW-CAPS-NB3.md` — probe record (12-image acceptance, order, persistence caveat).
- Temp copies only outside the repo (`b10_end.png`, `b05_start.png`, `linh_sheet.png`, `sheet_son_tinh.png`, `sheet_thuy_tinh.png`, probe images under `v11sheets_probe/`), as the brief instructs for attaching anchors. Nothing else written; `beats-v11.json`, `v7/`, `v9/`, `v10/` and `runs/tools/` untouched (the bible §5-top user-rule note was already present on disk when re-read). Nothing committed. No subagents launched. No Veo/video/audio generated.
- Helium tabs: one at a time via `phase.py` (open → action → close in `finally`); final `browse tabs --action list` returned `{"tabs":[]}`.
