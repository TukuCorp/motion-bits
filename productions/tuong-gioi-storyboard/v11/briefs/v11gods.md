# Brief v11gods: Sơn Tinh & Thủy Tinh character bible (story-true, culturally grounded, not game AI)

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
`productions/tuong-gioi-storyboard/v11/design/son-thuy-bible.md`: who Sơn Tinh and Thủy Tinh are in the legend, how Vietnamese visual tradition shows them, and a design for each with copy-paste NB3 prompt blocks and a negative list, so the next keyframe pass replaces the current designs.

## Why
User: the current Sơn Tinh / Thủy Tinh (`v11/pilot/frames/b11_start.png`, `b11_end.png`: a giant stone golem with a glowing orange core, and a teal scale-armoured knight on a dragon wave) "look like some game AI slop deities". The film follows the reference channel's painterly historical style (`teardown/quang-trung/LOOK.md`), where heroes are human, stern, in period dress, and scale comes from environment, light, armies and weather.

## Tasks
1. **Legend** (with sources, label each VERIFIED = primary/independent source with URL, CLAIMED, UNVERIFIED, NOT FOUND): Hùng Vương 18 and Mỵ Nương; the bride-price (voi chín ngà, gà chín cựa, ngựa chín hồng mao); Sơn Tinh = Tản Viên Sơn Thánh of Ba Vì: his powers and attributes (raising hills, magic items if any: say which source names a staff or book); Thủy Tinh: rain, wind, thunder, flood, his army of water creatures (thuồng luồng, cá, tôm, cua...); the battle ("nước dâng bao nhiêu, đồi núi cao bấy nhiêu"); the yearly floods. Use web search/fetch: vi.wikipedia "Sơn Tinh – Thủy Tinh", "Tản Viên Sơn Thánh", the textbook text (Ngữ văn 6), Đền Và / Đền Thượng Ba Vì heritage pages, and any museum or heritage page.
2. **Visual tradition** (sources + what each shows): Đông Sơn bronze drum figures (feather headdresses, feathered costumes, boats), Văn Lang reconstructions (loincloth/khố, short tunic, tattoos, blackened teeth, bronze axes, bronze daggers), Hàng Trống / Đông Hồ folk prints of the legend, temple statues of Tản Viên (royal robes, mũ), modern Vietnamese illustrations or animation of the tale. Note what is temple-era (later, robed) vs Văn Lang-era.
3. **Reference-style check**: extract 6 frames of heroes/generals from `source/quang-trung/source.mp4` (try 120-150 s, 320-380 s, 440-510 s; ffmpeg) into `v11/design/ref/` and describe their proportions, costume, faces, light, and how power is shown. (A parallel lane is doing the full teardown in `teardown/quang-trung/`; don't write there.)
4. **Design** for each god: human scale (heroic, not colossal bodies); era choice (recommend Văn Lang/Đông Sơn dress with a few god marks, and say why); face, age, hair, costume pieces, colours (inside the v11 palette: Sơn Tinh = earth/ochre/moss/stone grey + warm light; Thủy Tinh = deep teal/black-green + cold light), signature prop, and how the POWER is drawn: Sơn Tinh's mountains rising behind and under him, earth splitting, forest lifting; Thủy Tinh's flood, rain wall, lightning, water creatures in the waves. Scale cues the way the reference does (low angle, tiny army or villagers, banners).
5. **Prompt blocks**: one English NB3 character line per god (≤ 60 words, to paste after the STYLE_LOCK) + one staging line for b09, b10, b11, b11r each, keeping Linh's staging from `v11/beats-v11.json`. **Negative list**: no golem, no stone/lava body, no glowing chest core, no sci-fi or fantasy-game plate armor, no dragon-rider knight, no horns, no Western fantasy, no 3D render look.
6. A 2-row table "current design → new design" with the reason for each change.

## Constraints
Write only in `v11/design/`. No Flow, no image generation. Evidence labels on every factual claim; "NOT FOUND" is fine.

## Done when
son-thuy-bible.md has sections 1-6, ≥ 6 cited sources with URLs, 6 ref frames in `v11/design/ref/` that you opened.

## Report-back (mandatory last action)
`hc send t1m0 "v11gods finished: son-thuy-bible.md, <n> sources, 6 ref frames"`
