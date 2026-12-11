# v11veo notes — all remaining Veo 3.1 Lite takes for v11 (project cap 150 cr)

Outcome: **13 Veo winners delivered (b01–b12 incl. b11/b11r, ex. b13 card) in `takes/<id>.mp4`, all h264 1280×720 / 192 frames / 8.000 s. Original brief run (12 first takes) + 2026-12-12 extension (cap 200: b02 bà-portrait frame fix + epic retakes).**
Credits: 10 (pilot, before) → **200 project total (=200 cap)** = lane 190 (first takes 120 + retakes 70). Work /u/0 20→0 lane (30 incl. pilot); Personal /u/1 940→770. NB portrait edit 0 cr (820→820).
Files: winners above; strips `strip_<id>.png` (b11 strip in v11pveo lane — pilot kept); probes/prompts/logs in lane; rejected/superseded takes kept in lane named per beat.
Retakes (7 spends): winners b09=t2, b02=t2 (new bà portrait frame); rejected b10_t2 (text labels/dup figures), b09_t3, b10_t3, b11_t2, b11r_t2 (not clearly better — prior winners restored). No b07/b08 retakes (budget spent on tier-1 epics; neither clearly qualified).
Defects (winners): snap-backs b04 (partial ~1 s), b05 (~1.5 s), b09 (final tile), b10 (~1.3 s), b12 (partial eye-close ~1 s); green electric glow strong in b02/b04/b05; b06 smoke blob ~4–5.7 s; b11 pilot mid-frame gods-out ~3.8–6.2 s + shell morph (kept — extension t2 not clearly better).
Upload: TG review (personal /u/1 only) — original 24 winner files ("24 items added" + verified) plus extension b02 take/strip/frame ("3 items added" + verified, 25/25 timestamps present).
CREDITS.md reconciled ≤200 (v11veo Reconciliation + Extension addendum).

## Setup

- Driver copied from `lanes/v11pveo/` (lane.py, run_v11veo.py adapted from run_v11pveo.py, flow_v10_drive.js verbatim, goto_home.js, build_prompts.py rewritten for frame modes); `running_spent.txt` seeded 10; CAP=150 in lane guard.
- Order: b09, b10, b11r, b07, b08, then b01, b02, b03, b04, b05, b06, b12. b11 exists (approved); b13 verse card (no Veo).
- Frame modes: b02+b08 start frame only (ingredients=1, image-to-video wrapper, end-frame delta in MOTION, probe must not claim start+end interpolation); b04/b06/b11r pairs + MOTION demands clear continuous body/cloth/hair/FX motion, no static hold / no return to start pose; all other beats start+end (ingredients=2).
- Routing: Work /u/0 first (20 cr left at lane start), then Personal Pro /u/1 when Work balance <10 or probe fails. One Helium tab per beat (runner open in finally-closed), plain Approve only after probe (Veo 3.1 - Lite, 8-second, costing 10 credits, running+10≤150).
- Per take: 720p Original download, ffprobe, 3 fps strip (fps=3,scale=320:-2,tile=6x4) opened and judged below.
- Probe-guard incident (0 cr): first Personal attempts for b11r/b08/b01 were correctly quoted by Flow (Lite, 10 cr) but phrased duration “(8 seconds, 16:9)” / “(8s, 16:9)”; the guard inherited from v11pveo only accepted “8-second”, so the runner Rejected with no spend. Guard regex widened to the agent's variants, re-verified against all 12 saved probes (`check_probes.py`: all ok=True), then those three first takes were shot. They are first takes, not retakes. Intermittent Personal `balance=None` on first attempts (account-panel close race) similarly recovered on immediate re-read before any spend.

## Strip verdicts (3 fps strips opened by me; tiles left-to-right, 24 tiles = 8 s)

| beat | take | account | three phases read | characters move | snap-back | usable range (s) | notes |
|---|---|---|---|---|---|---|---|
| b09 | 1 | work | y (0–6 s) | y (Sơn thrusts/falls behind ridge; Linh kneels, scrambles up with shell) | y — last ~1.3 s returns to start composition (Sơn arms raised left cliff, Linh right rock) | approx 0.0–6.3 | 2.7–4 s Sơn occluded by cascading ridge debris; new golden ridge centre-frame 4–6.3 s differs from end frame; final tiles match start, not end. Beats use_range is [0,6] so tail snap-back may be trimmable — retake triage after all strips. |

| b10 | 1 | work | y (0–6 s) | y (wave crests/crashes/recades; Linh kneels→stands→steps; Thủy small on crest) | y — dragon wave + god reform in final ~1.3 s | approx 0.0–6.3 | Thủy Tinh tiny on wave crest throughout; wave-break holds ~4–6.3 s then previous composition returns. Beats use_range [0,8] so the tail matters — retake candidate (Sơn–Thủy priority). |
| b07 | 1 | personal | y | y (Thạch Sanh winds/leaps/axe-strikes; Linh braces, rises, advances with shell; serpent recoils) | n | approx 0.0–8.0 | Strong action; serpent morphs coiled python → long-neck dragon ~3–5 s then head low right with fire; final pose differs from start (no return). |
| b02 | 1 | personal | y | y (Linh only body: reach→shatter flinch→beads flare→dragged through door→into water) | n | approx 0.0–7.5 | Start-only mode worked; bead glow becomes green electric flames (stronger than spec thin glow); sinks past waist to head/shoulders by final tiles — best end ~5.5–6.5 s. |
| b03 | 1 | personal | partial y | y (elder head lowers/bows, drips; Linh tiptoe→staggers→bends shell to bag) | n | approx 0.0–8.0 (best 0–2, 5–8) | Shell already in Linh's hands tile 0; flare starburst ~1.7 s; middle 2–5 s slow/repetitive; final bowed-head hold differs from start. |
| b04 | 1 | personal | y | y (Linh tumbles→levels arms-wide→rides; Phoenix flaps across moon) | partial y — reclined tumble pose returns in final ~1 s | approx 0.0–6.0 (beats use [2,6]) | Green electric burst around Linh ~2–3 s; Phoenix reads small crow-like vs vast silhouette spec but beats continuously. Low-change pair still moved clearly. |
| b05 | 1 | personal | y | y (Linh swings shell; robbers recoil; chain whips; cart blasts) | y — intact cage cart + robbers reappear final ~1.5 s | approx 0.0–6.3 (beats use [1.5,6.5]) | Strong 0–6 s action; shell/chain glow morphs to green lightning; scene resets late. |
| b06 | 1 | personal | y (mostly) | y (both stride; lantern waist→raised→flare; Cuội points/shades eyes) | n | approx 0.0–4.0 and 6.0–8.0 | Dark teal smoke blob engulfs lower frame ~4–5.7 s (tiles 12–17); lantern raise + walk otherwise clear; low-change pair moved. |
| b12 | 1 | personal | y | y (Linh presses shell, recoils, shields/looks up; talismans ignite in row; eye snaps open) | partial y — eye mostly closes/dims in final ~1 s | approx 0.0–6.7 (eye hold ~4.7–6.0) | Neon ring at seal ~1–2 s; mint paint-splash blob fills right frame ~5–6.3 s as eye opens (flat/glossy break); turtle head compresses. |

| b11r | 1 | personal | y (0–4 s) | y (hair lifts → flinch behind shell → streams back, grip tightens) | n | approx 0.0–4.0 (beats use [0,4]) | Close-up holds end pose after ~4 s (tiles 12–23 near-static, outside use range); shell flare burst covers face edge ~1.7–2.3 s, debris speckles face ~2–3 s. Low-change pair still reads three phases inside 0–4 s. |
| b08 | 1 | personal | y | y (serpent rears→collapses burning; Linh sprints with shell; Thạch recoils/clears) | n | approx 0.0–6.5 (beats use [1,7]) | Start-only mode worked (ingredients=1, probe “animating your start frame”); shell glow trails as green ribbon ~2 s onward; final tiles Linh small/back-view into bright mouth — best before ~6 s. |
| b01 | 1 | personal | partial y | y-small (child hand raise, grandmother hand settles over it, chin lifts; lamp smoke) | n | approx 0.0–8.0 (beats use [1,7]) | Very subtle slow beat; joined hands/beads indistinct at strip scale; final chin-up joined-hands hold differs from start. |

## Retake triage (after all 12 first takes; 20 cr reserve = 2 retakes max, 1 per beat)

Criteria (brief): snap-back to start pose, frozen Linh, or broken creature/god. Priority: Sơn–Thủy (b09, b10, b11r), then b07/b08, then rest.
- **b09 — RETAKE (priority 1).** Snap-back in final ~1.3 s AND Sơn Tinh vanishes behind ridge debris from ~2.7 s through the follow-through (broken/absent god) — only his thrust reads before he is occluded. Usable 0–6 s exists, but the god who drives the beat is missing for most of it.
- **b10 — RETAKE (priority 2).** Snap-back inside the beat's use range [0,8]: broken wave movement ~4–6.3 s, then dragon wave + god reform to the start composition in the final tiles; Thủy Tinh is a tiny figure on the crest throughout (god barely reads).
- b11r: no snap-back / frozen Linh inside its 0–4 s use range — no retake.
- b07/b08: no snap-back; serpent morphs but stays readable and Linh acts throughout — no retake (priority tier not triggered).
- Rest: b04 partial late return and b05 late reset fall mostly outside their use ranges (usable segments cover the beats); b12 eye re-closes in the final ~1 s and the eye-splash blob is a look defect, but priority order puts Sơn–Thủy first and the reserve only covers 2 — recorded here, no retake. b01/b02/b03/b06: no snap-back to start pose (b06 has a mid smoke blob ~4–5.7 s, not a brief retake criterion).
- Retakes use the identical prompts/frames (take 2); superseded take-1 files are kept in this lane by the driver and the better take wins `takes/<id>.mp4` after strip comparison.

## Retake verdicts (take 2 strips + full-res spot frames viewed)

| beat | take 2 verdict | winner |
|---|---|---|
| b09 t2 | Three phases y; Sơn thrusts ridge clearly at ~1 s (full-res spot), grey wall locks left (matches end frame better than t1's golden mountain); Linh kneels→raises shell→stands. Snap-back only in the final tile (~7.7 s, Sơn reappears arms-up) vs t1's final ~1.3 s; Sơn still merges into the ridge as it rises (~2 s onward, same as t1). Usable approx 0.0–7.3 s. | **t2 kept** (`takes/b09.mp4` = t2; `strip_b09.png` = t2 strip; t1 file kept as `b09_superseded_t1_*.mp4` in lane). |
| b10 t2 | **Rejected.** Full-res spot at 1.0 s shows invented floating text labels (“Thủy Tinh”, “Linh”) and duplicated spearmen figures bursting from a fire peak — broken gods + generated text. Wave-break/calmer tail is marginally longer, but the final ~0.3 s still reforms the dragon wave + both gods (both takes end on that tableau at 7.6 s). | **t1 restored** (`takes/b10.mp4` = t1; `strip_b10.png` = t1 strip; rejected t2 kept as `b10_retake_t2_rejected_textlabels.mp4` in lane). Spend still counts (10 cr). |

Final snap-back list (winner takes, strip-level): **b04** (partial, final ~1 s), **b05** (final ~1.5 s scene reset), **b09** (final tile only), **b10** (final ~1.3 s wave/gods reform), **b12** (partial — eye closes/dims final ~1 s). All other winners: no snap-back. Usable ranges in the table above already exclude the snap-back tails except b10/b12 whose beats use [0,8].

## Upload (TG review)

- Stock script (`review/gphotos_upload.py --album "TG review"`, personal /u/1 only, account printed `t***@gmail.com via /u/1/`): the single 24-file batch (97.4 MB together) exceeded browse's 50 MB-per-call limit, so it fell back per-file; selector attempts mostly timed out on the Import file-input race and the menu fallback uploaded the files (no "not confirmed" lines; picker debug below proved landing). The stock album step then crashed (`photo '12 Dec 2026, 00:04:53' not found in picker` = b11r.mp4) before clicking Done — nothing added yet.
- Diagnosis (`debug_picker.py`): picker initial window already showed our newest files with exact timestamp labels (e.g. `Video – Landscape – 12 Dec 2026, 00:15:07` = b09.mp4) — uploads had landed; the v11keys-style adder's aggressive paging scrolled past the virtual-list top items and false-reported all missing.
- Fix (`add_album_v11veo.py` rewritten paging): poll visible window without scrolling, click timestamp matches (`OK:` ×24), page half a viewport at a time. Result: `selected 24, missing/failed 0`, status line **"24 items added to album"**.
- Independent verification (`verify_album.py`, incremental half-viewport scroll collecting every virtual window): **all 24 timestamps present, missing: []** (74 distinct labels collected; first jump-to-bottom pass had skipped the middle segment — superseded by this pass). Album: https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK (screenshot `gphotos_album.png` in lane). Never work account, never shared.

## Extension (2026-12-12, cap 150 → 200)

Instruction via hc from t1m0 (user-approved): (1) b02 portrait fix 0 cr, old kept as `b02_start_oldportrait.png`; (2) b02 retake start-only; (3) remaining ≤200 only for epic retakes b09, b10, b11, b11r, then b07, b08 — only where clearly bigger/fixes a defect, max one each this round, no calm beats. Guards (lane CAP + orchestrator) raised to 200.

- **Portrait fix (0 cr, Personal 820→820):** NB3 quota was 0 (~10 h reset) — first attempt generated nothing and downloaded the source tile (verified by viewing). Switched in the same project to NB2.1 (free per Flow dialog), resubmitted the same prompt, downloaded the edited tile (pixel-diff vs source 8.66 meanAbs; full-res view + portrait crop viewed): altar portrait is now a B&W memorial photo of bà (grey bun, dark áo bà ba), rest of frame preserved. Lanczos 1920×1080, promoted to `frames/b02_start.png`; raw/evidence in lane (`b02_start_ba_edit_raw.png` = wrong-tile source download kept for transparency, `b02_start_ba_edit2_tile2.png`, crops).
- **b02 t2 (160 cr) — WINNER:** bà portrait readable through altar tiles; bowl shatter ~1.7 s, bead flare, drag through door into black water; final waist-deep hands-clasped pose closer to spec than t1 (head/shoulders). No snap-back. `strip_b02.png` = t2 strip; t1 kept superseded in lane.
- **b09 t3 (170) — rejected:** staff thrust+sparks read longer (~1–2.5 s) but ridge is a single peak (not end-frame wall) and snap-back returns tiles 22–23 vs t2's final tile only. t2 restored.
- **b10 t3 (180) — rejected:** crash reads, but Linh shrinks to ~10% from ~5 s (t1 keeps ~20% readable scale at full-res spots) and dragon wave still reforms at the end. t1 restored.
- **b11 t2 (190) — rejected:** boulder arc much clearer and no shell-egg morph, but mid-frame (~4–6 s) is emptier grey debris with tiny Linh and the end returns to the start tableau, vs pilot t1's centre spire-wall rise and flung end poses. Pilot t1 restored (still the `takes/b11.mp4` winner; its strip stays in the v11pveo lane).
- **b11r t2 (200) — rejected:** flare burst swallows shell + face edge ~1.3–2.3 s (worse than t1's contained flare). t1 restored.
- **b07/b08: no retakes** — budget exhausted by tier-1 list in priority order; neither clearly qualified anyway (b07: strong continuous action, no snap-back, serpent morph only; b08: green ribbon trail + tiny final Linh, no snap-back). Stop condition met at exactly 200.
- Extension uploads: b02 winner take + strip + fixed frame via stock script ("3 items added to album"; its closing label check false-flagged on the virtual window as before) — independent incremental-scroll verification: **25/25 timestamps present** (77 distinct labels collected). Rejected retakes not uploaded.

## Closeout

- Done-when: (1) all 13 Veo winners exist, ffprobe 1280×720 8.000 s (`final_check.py`: 13/13 OK — its "PROBLEMS" line is only b11's strip living in the v11pveo lane, expected): **yes**. (2) `CREDITS.md` reconciled, project total 200 ≤200 (extension addendum): **yes**. (3) strips viewed (3 fps opened by me incl. every retake; b09/b10/b11 full-res spots): **yes**. (4) takes + strips (+ fixed b02 frame) uploaded to TG review and independently verified: **yes** (25/25).
- Routing/credits: Work /u/0 first (b09, b10; 20→0), then Personal /u/1 (940→820); every Approve plain-only after probe (Lite/8 s/10 cr; b02/b08 single-frame probes + ingredients=1). No sign-in/2FA/captcha; account switcher never used; one Helium tab at a time, closed in `finally` (final `browse tabs` list empty).
- Writes confined to: `v11/pilot/takes/*.mp4` (13 winners), `v11/pilot/lanes/v11veo/` (driver copy + adaptations, prompts, probes, logs, strips, spot frames, NB-edit evidence, this NOTES.md), `v11/pilot/CREDITS.md`, repo-root `activeContext.md` (v11veo section), TG review album (+ lane `gphotos_album.png` screenshots). Extension also intentionally changed `v11/pilot/frames/b02_start.png` (bà portrait fix; original kept as `lanes/v11veo/b02_start_oldportrait.png`). Beats/briefs untouched. Nothing committed. No subagents launched.
