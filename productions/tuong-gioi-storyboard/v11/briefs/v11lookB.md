# Brief v11lookB: switch v11 to look B (ink + limited colour), then finish the b11 and b07 pilot pairs in it (NB3, 0 cr)

Project root: `C:/Users/tukum/Downloads/motion-bits`. Folder `V = productions/tuong-gioi-storyboard/v11/`.

## Decision (user, 2026-12-11)
Look **B** from `V/pilot/lanes/v11epic/b11_start_B.png` is the look of the whole v11 teaser: Vietnamese thủy mặc ink wash with thin muted colour washes. The painterly STYLE_LOCK is retired.

New STYLE_LOCK (use verbatim everywhere):
"Vietnamese thủy mặc ink-wash painting on warm rice paper, expressive dry-brush strokes and ink splatter, grey ink tones with thin muted colour washes on key subjects only (ochre earth, teal-black water, jade #2fbfa5 light), misty atmospheric depth, big simple readable shapes, no text, no letters, no watermark."

## Part 1: docs (no browser)
1. `plans/2026-12-11-tg-v11-workflow.md`: replace the STYLE_LOCK in §3 with the new one; add one line to §3: "Look B chosen 2026-12-11; style anchor image 1 = V/pilot/lanes/v11epic/b11_start_B.png"; in §1b T2 replace the near-black palette rule with "ink-grey paper base, colour only as thin washes on key subjects, jade reserved for Linh's shell"; in §3b N1 set the style anchor to b11_start_B.png.
2. `V/beats-v11.json`: swap the old STYLE_LOCK prefix in every `start_frame_prompt_en` (and any other field that repeats it) for the new one. Update `V/tools/lint_beats.py` if it hard-codes the old style text. Run `python -X utf8 V/tools/lint_beats.py` → must print OK.
3. Copy b11_start_B.png to `V/design/style_anchor_B.png`.

## Part 2: frames (Flow, Personal Pro /u/1, 0 cr; driver: copy `V/pilot/lanes/v11epic/` into `V/pilot/lanes/v11lookB/`)
Reference order for every generation: image 1 = style_anchor_B.png (style only), then the character sheets in the shot, then linh_sheet (`productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png`). Name each role in the prompt.
1. **b11 start**: short follow-up edits in the SAME chat that made B (project and tile ids in `V/pilot/lanes/v11epic/NOTES.md`): (a) the land rises as several tiers of a whole mountain range across the left half, with forests sliding off; (b) the flood wall towers clearly above the highest peak, curling over; (c) the serpent's body coils through the whole wave (head bigger than a house), not a tidy S-curve; (d) Linh and both gods slightly smaller (Linh about 15 %, gods about 10-12 %). Keep-clause for the look, the gods' identity and the layout. Max 3 edits. Save as `V/pilot/frames/b11_start.png` (old one → lane folder `b11_start_painterly.png`, same for the end).
2. **b11 end**: follow-up edit of the fixed start: the mountain wall has broken the wave, the spray column collapsing, rock debris arcing, the serpent thrown back, both gods recoiling, Linh advanced across the gap. pose_check must be OK with changed in [0.15, 0.35] (`productions/tuong-gioi-storyboard/runs/tools/pose_check.py`, full paths).
3. **Thạch Sanh sheet** `V/design/sheet_thach_sanh.png` in look B (1-2 tries): young Vietnamese woodcutter, bare-chested or a plain brown short tunic, rope belt, a big woodcutter's axe, kind but fierce face, human proportions. Use the b07/b08 descriptions in beats-v11.json and STORY.md.
4. **b07 pair** from beats-v11.json b07 (start_frame_prompt_en + end_frame_delta_en), rewritten in look B with the user's scale rule: humans human-sized, the Chằn Tinh a HUGE serpent-monster filling the cave (real beast anatomy, no armour or glowing core). The end frame is a same-chat follow-up. pose_check OK in range. The old pair → lane folder `b07_*_painterly.png`.

## Gates and output
- `V/pilot/lanes/v11lookB/sheet.png`: labelled grid of the new b11 pair, b07 pair and the Thạch Sanh sheet; you opened it.
- Upload the 4 frames + sheet_thach_sanh + sheet.png: `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" <files>` after closing your tab.

## Constraints
0 credits; any quote > 0 → Reject and stop. NB3 calls ≤ 16. One Helium tab, closed in a finally. Never sign in or switch accounts. Write only in the files named above, `V/pilot/frames/` and `V/pilot/lanes/v11lookB/`.

## Done when
Lint OK; both pairs pass pose_check; NOTES.md starts with ≤ 10 summary lines (calls, balance, changed values, defects); uploaded.

## Report-back (mandatory last action)
`hc send t1m0 "v11lookB finished: lint OK, b11 changed=<x>, b07 changed=<y>, uploaded, <calls> NB3, 0 cr"`
