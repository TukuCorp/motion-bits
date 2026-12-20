# Image generation log (c-manhua, project `son-thuy`)

All generations go through `banana.py image --project son-thuy` (Nano Banana 3, free quota; no credits, no `--fallback`).
`images_used` counts every Nano Banana 3 generation spent by this lane (including any redo), not download rescues.
**images_used = 18** (rows 1–18; 0 credits; 7 chain images = the ≤8 extra allowed for the motion test).

| # | asset | prompt | refs | chat / project URL | result |
|---|---|---|---|---|---|
| 1 | `look/style_a.png` | `prompts/style_a.txt` | none | <flow-link> | generated; auto-download missed, rescued from the same chat via `prompts/rescue_style_a.py` (no new generation) |
| 2 | `look/style_b.png` → `look/style.png` | `prompts/style_b.txt` | none | <flow-link> | generated + downloaded; kept as style.png |
| 3 | `look/son-tinh.png` | `prompts/son-tinh.txt` | style.png | <flow-link> | generated; 5 views readable; lapel wrap → Văn Lang pullover tunic fixed with one edit (v1 kept as `look/son-tinh_v1.png`) |
| 4 | `look/thuy-tinh.png` | `prompts/thuy-tinh.txt` | style.png | <flow-link> | generated; 5 views readable; lapel wrap → Văn Lang pullover tunic fixed with one edit (v1 kept as `look/thuy-tinh_v1.png`) |
| 5 | `look/son-tinh.png` (edit) | `prompts/son-tinh-fix.txt` | `--continue` chat 3 | <flow-link> | round-neck pullover tunic with bronze left-shoulder clasp; faces, staff, book, feathers, poses held |
| 6 | `look/thuy-tinh.png` (edit) | `prompts/thuy-tinh-fix.txt` | `--continue` chat 4 | <flow-link> | round-neck pullover tunic with bronze left-shoulder clasp; faces, water strike, hair, sash held |
| 7 | `look/my-nuong.png` | `prompts/my-nuong.txt` | style.png | <flow-link> | generated, 5 views readable; hands, dress, gold/crimson palette and silhouette clean, **no edit needed** |
| 8 | `look/location.png` | `prompts/location.txt` | style.png | <flow-link> | generated: karst peaks + winding ridge path + stilt houses screen-left, flooded paddies, river, stilt houses and lightning sea screen-right; no people, no text |
| 9 | `look/hero-1.png` | `prompts/hero-1.txt` | style, son-tinh, thuy-tinh, location | <flow-link> | generated: opening clash, Sơn Tinh left staff-down onto erupting karst slabs, Thủy Tinh right on wave crest with serpent-headed water whip; both fighters readable |
| 10 | `look/hero-2.png` | `prompts/hero-2.txt` | style, son-tinh, thuy-tinh, location | <flow-link> | generated: mid-air fist-to-heel contact, both fighters in contact, red/black burst, shattered panel border, valley below |
| 11 | `look/hero-3.png` | `prompts/hero-3.txt` | style, son-tinh, my-nuong, location | <flow-link> | generated: Sơn Tinh foreshortened fist crushes the water spear piercing his shoulder, blood/rain, Mỹ Nương behind raising the bronze drum |
| 12 | `test/frames/k1.png` (chain 1/7) | `prompts/chain-k1-windup.txt` | `--continue` hero-1 chat | <flow-link> | wind-up: Thủy Tinh cocks arm back, serpent maw nearer; Sơn Tinh sinks lower; same framing/light |
| 13 | `test/frames/k2.png` (chain 2/7) | `prompts/chain-k2-launch.txt` | `--continue` same chat | <flow-link> | launch: Sơn Tinh swings the staff up and forward with both hands, slabs tilt; serpent lunges left; both in frame |
| 14 | `test/frames/k3.png` (chain 3/7) | `prompts/chain-k3-smear.txt` | `--continue` same chat | <flow-link> | smear: model-painted ochre/cream staff-swing smear arcs and teal whip smears; same framing/light |
| 15 | `test/frames/k4.png` (chain 4/7) | `prompts/chain-k4-contact.txt` | `--continue` same chat | <flow-link> | contact: serpent head slams into Sơn Tinh's staff at centre, white spray + shards burst, Sơn Tinh on one knee, Thủy Tinh leaning forward |
| 16 | `test/frames/k5.png` (chain 5/7) | `prompts/chain-k5-impact.txt` | `--continue` same chat | <flow-link> | red/black impact frame: crimson field, black-and-cream ink rendering of the same contact, both fighters readable in place |
| 17 | `test/frames/k6.png` (chain 6/7) | `prompts/chain-k6-aftermath.txt` | `--continue` same chat | <flow-link> | aftermath: normal colour, serpent burst into white spray, Sơn Tinh skids on one knee with staff planted, Thủy Tinh flung back on collapsing wave |
| 18 | `test/frames/k7.png` (chain 7/7) | `prompts/chain-k7-recovery.txt` | `--continue` same chat | <flow-link> | recovery: Sơn Tinh back on his feet, staff planted; Thủy Tinh balances on the settling wave; both glare, debris settling |
