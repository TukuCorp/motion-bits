# Brief v11epic: make the Sơn Tinh – Thủy Tinh clash epic: 3 look variants of b11, same epic composition (NB3, 0 cr)

Project root: `C:/Users/tukum/Downloads/motion-bits`. Driver: copy `productions/tuong-gioi-storyboard/v11/pilot/lanes/v11b11fix/` (or v11sheets) into `productions/tuong-gioi-storyboard/v11/pilot/lanes/v11epic/`.

## Why (user verdict on the current b11, `v11/pilot/frames/b11_start.png`)
"Mediocre, not epic enough for a fight of such scale; the thủy mặc version was even better despite no color." The thủy mặc version is `productions/tuong-gioi-storyboard/v8/prod/frames/s08_start.png`. Claude's diagnosis of the current frame: a flat medium tableau. The gods take up 40 % of the frame at the same depth as Linh, so it reads as three people on rocks; the land does almost nothing (a small wall); everything is evenly detailed and coloured with no focal point; there is no sky-sized force. s08 works because the forces are colossal (whole peaks torn up), there is big empty sky, atmospheric depth over a mountain range, a tiny running Linh as the scale reference, a strong diagonal, and one jade accent on monochrome ink.

## Rules that still hold
Gods are human-proportioned, at most about 1.3× a man (identity from `v11/design/sheet_son_tinh.png` and `sheet_thuy_tinh.png`; no golem, armour, horns or trident; Thủy Tinh does not ride the serpent). Beasts can be huge. Linh is from `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png`. The scale comes from the LAND and the WATER, not from the gods' bodies.

## The epic composition (same for all 3 variants)
Extreme wide shot, low camera on the cracked rock spine, 24 mm feel, horizon low, about 45 % of the frame is storm sky.
- **Left half:** an entire mountain range tearing up out of the drowned plain in tiers, sheets of earth and whole forests sliding off the rising slopes, waterfalls of soil. Sơn Tinh stands small but commanding on the highest rising peak (about 10-14 % of frame height), staff thrust skyward, silhouetted against a lightning flash.
- **Right half:** a flood wall taller than the mountains curling over like a cliff of water, rain sheets, and inside it the colossal thuồng luồng coiling: its head larger than a village house, its body arching through the wave. Thủy Tinh rides the crest on his own feet (about 10-14 %), hair whipping, both arms driving the wave down.
- **Centre:** the collision line where the wave hits the rising mountain: a vertical explosion of spray and rock taller than everything else. This is the brightest point of the frame.
- **Below:** tiny flooded villages, rice fields and a bamboo dyke for scale.
- **Foreground left third:** Linh at about 15-18 % of frame height, 3/4 front, running along the cracked spine toward the gap, shell held forward and flaring jade (the strongest colour accent in the frame).
- Strong diagonal from lower-left (Linh) to the upper-right (serpent head); clear value grouping (dark mountain mass vs pale water wall).

## Variants (one start frame each, follow-up edits allowed)
- **A, thủy mặc (as in v8):** monochrome ink wash on rice paper, dry-brush strokes, ink splatter, only jade `#2fbfa5` in colour. Image 1 = `v8/prod/frames/s08_start.png` as STYLE ONLY ("image 1 is the brush and ink style to match, not its characters or content").
- **B, ink + limited colour:** the same ink wash, plus thin muted washes: ochre on Sơn Tinh and the earth, teal-black on the water, jade on the shell, everything else grey ink. Image 1 = s08_start (style).
- **C, painterly dark:** the v11 STYLE_LOCK matte painting, near-black dominant, one cold lightning key. Image 1 = `v9/pilot/frames/b10_end.png` (style).
Attach in this order for all: image 1 style, image 2 sheet_son_tinh, image 3 sheet_thuy_tinh, image 4 linh_sheet, and name each role in the prompt (N1/N3 in `plans/2026-12-11-tg-v11-workflow.md` §3b).

## Output
- `v11/pilot/lanes/v11epic/b11_start_A.png`, `_B.png`, `_C.png` (1920×1080), and `variants.png`: a 2×2 grid of A, B, C plus the current b11_start, labelled.
- Do NOT overwrite `v11/pilot/frames/`; the user picks first.
- Upload the 3 variants plus variants.png: `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" <4 files>` (after closing your own tab).

## Constraints
0 credits, Personal Pro `/u/1`; any quote > 0 → Reject and stop. NB3 calls ≤ 12. One Helium tab, closed in a finally. Never sign in or switch accounts. Write only in `v11/pilot/lanes/v11epic/`.

## Done when
3 variants + variants.png exist and you opened them; for each, NOTES.md checks the composition item by item (mountain range rising, sky-tall wave, giant serpent, collision spray, villages, Linh size/facing, gods' size, nothing banned) with PASS/FAIL; uploaded.

## Report-back (mandatory last action)
`hc send t1m0 "v11epic finished: variants A/B/C uploaded to TG review, <calls> NB3 calls, 0 cr"`
